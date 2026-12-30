# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-6
- source: US6243207B1
- example: Equations (15) in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.112
- half_field_deg: 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display that the user looks into without wearing it. It shows a virtual image and
has a large distance to the eye, so that the image stays sharp when the eye moves by 9 mm. The light
is followed from the eye to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 35 in front of surface 1.
- Entrance pupil diameter: 4.
- Half field: 20.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.34425 | 16.590908 | 1.590853 / 61.9042 | element 1 |
| 2 | -55.68133 | 3 | 1.752327 / 30.3944 | element 2 |
| 3 | 224.4052 | 0.1 | air |  |
| 4 | 41.99334 | 8.854807 | 1.62 / 60.3 | element 3 |
| 5 | 101.12743 | 21.032002 | air |  |
| 6 | 27.60385 | 13.502596 | 1.533368 / 65.9251 | element 4 |
| 7 | -65.96967 | 5.164372 | air | asphere |
| 8 | -39.17709 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 51.70521 | 3.773428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | 2.79861E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (17) in text.md. For this example the patent does not print it, but nearly all others of this embodiment have it. |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- The patent does not print the two aspheric terms of this example. A4 of surface 7 is calculated
  from the relation of the patent, a_32 = (k_32/f)^3 with k_32 = 1.4 and f = 46.112. The focal
  length is that of the other examples. The term b_32 (A6) is missing, so the lens is not sharp away
  from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
