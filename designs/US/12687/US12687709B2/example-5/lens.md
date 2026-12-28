# Camera lens, 17 elements, 102.9 mm, f/2.85

- lens: US12687709B2/example-5
- source: US12687709B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.9
- f_number: 2.85
- half_field_deg: 12.01
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and one aspheric surface. The focal length is
102.9 mm at f/2.85, with a half field of 12.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 281.4565 | 4.042 | 1.8485 / 43.79 | element 1 |
| 2 | -254.6508 | 2.526 | air |  |
| 3 | 114.524 | 1.2 | 1.85451 / 25.15 | element 2 |
| 4 | 40.7834 | 7.528 | 1.59319 / 67.9 | element 3 |
| 5 | -338.1593 | 0.2 | air |  |
| 6 | 42.8169 | 3.939 | 1.59319 / 67.9 | element 4 |
| 7 | 155.8083 | 3 | air |  |
| 8 | -223.9031 | 1.223 | 1.5186 / 69.89 | element 5 |
| 9 | 42.816 | 2.098 | air |  |
| 10 | 151.8246 | 1.2 | 1.7495 / 35.25 | element 6 |
| 11 | 30.8506 | 3.79 | 1.94594 / 17.98 | element 7 |
| 12 | 53.8828 | 23.577 | air |  |
| 13 | infinity | 21.246 | air | stop |
| 14 | 108.3408 | 3.055 | 1.8485 / 43.79 | element 8 |
| 15 | -203.442 | 0.2 | air |  |
| 16 | 67.4695 | 1.2 | 1.85451 / 25.15 | element 9 |
| 17 | 31.8859 | 6.5 | 1.59319 / 67.9 | element 10 |
| 18 | -140.2381 | 2 | air |  |
| 19 | 216.9695 | 1.2 | 1.8919 / 37.13 | element 11 |
| 20 | 33.9171 | 3.218 | air |  |
| 21 | 126.0145 | 1.2 | 1.59349 / 67 | element 12 |
| 22 | 27.2774 | 3.571 | 1.94594 / 17.98 | element 13 |
| 23 | 40.9231 | 2 | air |  |
| 24 | 35.5779 | 5.995 | 1.83481 / 42.73 | element 14 |
| 25 | 166.9394 | 1 | air |  |
| 26 | 117.0398 | 2 | 1.902 / 25.26 | element 15 |
| 27 | 22.65 | 10 | 1.762 / 40.11 | element 16 |
| 28 | -2467.5977 | 14.472 | air |  |
| 29 | -19.9041 | 1.2 | 1.5168 / 64.13 | element 17, asphere |
| 30 | -33.779 | 16.993141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 29 | 0 | 1.9594E-05 | -1.65107E-08 | 2.48794E-10 | -8.47293E-13 | 1.5741E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.9 | mm | 0.412 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.67 | mm | 0.0667 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.01 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 16.9931): the printed rows reproduce f=102.9 and all four
  group focal lengths but give a back focus of 16.99, not 16.67 (and neither value adds up to the
  printed TL 151.46).
