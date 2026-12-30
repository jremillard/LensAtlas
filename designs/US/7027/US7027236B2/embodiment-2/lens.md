# Document scanner lens, 5 elements, 90.289 mm, f/4.68

- lens: US7027236B2/embodiment-2
- source: US7027236B2
- example: Embodiment 2, tables 4 and 5 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.289
- f_number: 4.68
- half_field_deg: 17.9
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Original reading lens, original
reading lens unit, original reading device, and image forming device". It has 5 elements and 1
aspheric surface. The focal length is 90.289 mm at f/4.68, with a half field of 17.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), column ne; the printed focal length belongs to it.
  The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 429.811 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.225 | 5.29 | 1.71615 / 53.94 | element 1 |
| 2 | 54.095 | 0.1 | air |  |
| 3 | 25.73 | 7.74 | 1.72793 / 37.99 | element 2 |
| 4 | infinity | 1.8 | 1.67764 / 32.17 | element 3 |
| 5 | 14.115 | 9.87 | air |  |
| 6 | infinity | 5.29 | air | stop |
| 7 | -40.735 | 2.37 | 1.69417 / 31.08 | element 4, asphere |
| 8 | -124.39 | 7.94 | air |  |
| 9 | -111.887 | 10.67 | 1.48914 / 70.44 | element 5 |
| 10 | -21.225 | 81.90795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 10.0358 | 1.68617E-06 | 3.08889E-08 | -1.82958E-12 | 2.65356E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.289 | mm | 0.361 | printed | Embodiment 2, tables 4 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 is printed as 0.000, which means a plane.
- The patent also prints the contact glass (3.2 mm) on which the original lies and the cover glass
  (1 mm) of the sensor, but not their distances from the lens. They are left out here.
- The object distance is calculated from the printed magnification. The lens images an original up
  to 152.4 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
