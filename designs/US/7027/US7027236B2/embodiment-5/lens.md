# Document scanner lens, 5 elements, 45.466 mm, f/4.5

- lens: US7027236B2/embodiment-5
- source: US7027236B2
- example: Embodiment 5, tables 13 and 14 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.466
- f_number: 4.5
- half_field_deg: 18.5
- magnification: -0.11102
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Original reading lens, original
reading lens unit, original reading device, and image forming device". It has 5 elements and 1
aspheric surface. The focal length is 45.466 mm at f/4.5, with a half field of 18.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), column ne; the printed focal length belongs to it.
  The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 428.551 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.26 | 5.5 | 1.52033 / 58.96 | element 1 |
| 2 | 53.45 | 0.28 | air |  |
| 3 | 12.05 | 4.53 | 1.72793 / 37.99 | element 2 |
| 4 | 27 | 1.5 | 1.74707 / 27.76 | element 3 |
| 5 | 7.01 | 4.78 | air |  |
| 6 | infinity | 3.04 | air | stop |
| 7 | -20.7 | 2.2 | 1.69417 / 31.08 | element 4, asphere |
| 8 | -60 | 2.11 | air |  |
| 9 | -71.35 | 6.46 | 1.51872 / 64.2 | element 5 |
| 10 | -10.71 | 32.48758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 8.5534 | -5.26167E-06 | -6.52563E-07 | 4.18597E-08 | -6.36752E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.466 | mm | 0.182 | printed | Embodiment 5, tables 13 and 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the contact glass (3.2 mm) on which the original lies and the cover glass
  (1 mm) of the sensor, but not their distances from the lens. They are left out here.
- The object distance is calculated from the printed magnification. The lens images an original up
  to 152.4 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
