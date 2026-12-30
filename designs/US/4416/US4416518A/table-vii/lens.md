# Zoom lens, 9 elements, 15 mm, f/1.8

- lens: US4416518A/table-vii
- source: US4416518A
- example: TABLE VII and TABLE VIII in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 1.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Philips with aspheric surfaces on the moving elements, so that each moving group is a
single lens. It is one position of an eightfold zoom for small film formats and television tubes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.985 | 2.499 | 1.734359 / 28.17 | element 1 |
| 2 | 31.271 | 13.466 | 1.622857 / 60.11 | element 2 |
| 3 | 180.118 | 0.05 | air |  |
| 4 | 60.986 | 5.533 | 1.622857 / 60.11 | element 3, asphere |
| 5 | 184.952 | 19.067 | air |  |
| 6 | -318.707 | 0.94 | 1.591288 / 60.94 | element 4 |
| 7 | 11.422 | 7.021 | air | asphere |
| 8 | -10.909 | 0.636 | 1.591288 / 60.94 | element 5 |
| 9 | -136.669 | 3.649 | air |  |
| 10 | 135.62 | 1.848 | 1.734359 / 28.17 | element 6 |
| 11 | -24.21 | 16.404 | air |  |
| 12 | -39.414 | 10 | 1.615176 / 58.34 | element 7, asphere |
| 13 | -7.702 | 0.705 | 1.812529 / 25.3 | element 8 |
| 14 | -13.685 | 0.969 | air |  |
| 15 | -99.112 | 2.417 | 1.622857 / 60.11 | element 9 |
| 16 | -14.931 | 22.2 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.168233 | -5.59326E-08 | 1.64888E-10 | 0 | 0 |
| 7 | -0.755918 | 1.61978E-05 | -4.29937E-07 | 0 | 0 |
| 12 | 0 | -2.2386E-04 | -1.06579E-06 | 0 | 0 |
| 16 | 0 | -3.68018E-06 | 2.28552E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | TABLE VII and TABLE VIII in text.md |
| bf | paraxial focus from the last surface |  | 22.2 | mm | 0.09 | printed | TABLE VII and TABLE VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not name the wavelength of the indices. They are those of the e line: 1.622857
  with the Abbe number 60.11 is the glass SK16, which has 1.62286 and 60.1 there, and 1.62041 at the
  d line.
- Aperture: F/1.8 is printed in the claims, with this table.
- The patent gives a zoom range of 7.5 to 60 mm; the table is for 15 mm, the other positions are
  only a drawing.
- C is the curvature at the vertex, lambda the conic constant K, and epsilon 2 to 5 are the terms of
  the powers 4, 6, 8 and 10. The formula itself is an image in the text; with this reading the focal
  length, the image distance and the sharpness come out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
