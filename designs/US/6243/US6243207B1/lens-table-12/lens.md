# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-12
- source: US6243207B1
- example: Equations (23) in text.md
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
| 1 | 57.12941 | 16.680182 | 1.614935 / 54.107 | element 1 |
| 2 | -46.27543 | 3 | 1.753322 / 29.2884 | element 2 |
| 3 | 308.46978 | 0.1 | air |  |
| 4 | 38.05458 | 13.868119 | 1.487 / 70.4 | element 3 |
| 5 | 293.50877 | 20.101568 | air |  |
| 6 | 28.03696 | 8.406043 | 1.675762 / 51.4159 | element 4 |
| 7 | 125.69552 | 6.342776 | air |  |
| 8 | -36.16103 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 29279.63461 | 3.516729 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | 8.15921E-05 | -2.13534E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (23) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- The table was read by an AI from the text of the patent and traced before it was taken.
