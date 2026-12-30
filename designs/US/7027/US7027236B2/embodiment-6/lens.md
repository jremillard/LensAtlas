# Document scanner lens, 5 elements, 45.321 mm, f/4.49

- lens: US7027236B2/embodiment-6
- source: US7027236B2
- example: Embodiment 6, tables 16 and 17 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.321
- f_number: 4.49
- half_field_deg: 18.6
- magnification: -0.11102
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Original reading lens, original
reading lens unit, original reading device, and image forming device". It has 5 elements and 1
aspheric surface. The focal length is 45.321 mm at f/4.49, with a half field of 18.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), column ne; the printed focal length belongs to it.
  The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 429.331 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.35 | 4.81 | 1.52033 / 58.96 | element 1 |
| 2 | 58.6 | 0.1 | air |  |
| 3 | 11.39 | 4.4 | 1.72793 / 37.99 | element 2 |
| 4 | 22.08 | 1.5 | 1.74707 / 27.76 | element 3 |
| 5 | 6.63 | 4.77 | air |  |
| 6 | infinity | 3.98 | air | stop |
| 7 | -19.4 | 1.08 | 1.69415 / 31.16 | element 4 |
| 8 | -42.78 | 1.76 | air | asphere |
| 9 | -139 | 6.48 | 1.51872 / 64.2 | element 5 |
| 10 | -11.3 | 33.51028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -25.56561 | 9.06106E-06 | 7.22264E-07 | -9.79896E-09 | 8.46917E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.321 | mm | 0.181 | printed | Embodiment 6, tables 16 and 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the contact glass (3.2 mm) on which the original lies and the cover glass
  (1 mm) of the sensor, but not their distances from the lens. They are left out here.
- The object distance is calculated from the printed magnification. The lens images an original up
  to 152.4 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
