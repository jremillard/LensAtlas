# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-3
- source: US6243207B1
- example: Equations (11) in text.md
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
| 1 | 50.05161 | 19.201337 | 1.556786 / 64.1245 | element 1 |
| 2 | -42.93164 | 3 | 1.750946 / 32.0814 | element 2 |
| 3 | 3414.53698 | 0.1 | air |  |
| 4 | 38.22049 | 20.261766 | 1.487 / 70.4 | element 3 |
| 5 | -836.90401 | 13.906944 | air |  |
| 6 | 29.70857 | 6.730841 | 1.591505 / 61.8656 | element 4, asphere |
| 7 | 183.26213 | 6.224333 | air |  |
| 8 | -30.65892 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 91.55184 | 2.595622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | 2.20299E-06 | -2.45065E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- The table was read by an AI from the text of the patent and traced before it was taken.
