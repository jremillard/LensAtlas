# Camera lens, 8 elements, 50.5 mm, f/1.43

- lens: US8964096B2/embodiment-6
- source: US8964096B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.5
- f_number: 1.43
- half_field_deg: 23.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 8
elements and one aspheric surface. The focal length is 50.5 mm at f/1.43, with a half field of 23.66
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.219 | 5.995 | 1.78542 / 47.9 | element 1 |
| 2 | 507.56 | 0.5 | air |  |
| 3 | 25.36 | 4.222 | 1.743972 / 44.8 | element 2 |
| 4 | 36.253 | 2.021 | air |  |
| 5 | 62.808 | 2 | 1.620212 / 36.3 | element 3 |
| 6 | 16.916 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -18.8 | 2.505 | 1.805181 / 25.4 | element 4 |
| 9 | 491.055 | 6.156 | 1.83481 / 42.7 | element 5 |
| 10 | -33.024 | 0.5 | air |  |
| 11 | -249.48 | 5.969 | 1.744331 / 43.9 | element 6 |
| 12 | -34.996 | 0.5 | air |  |
| 13 | 96.43 | 1.96 | 1.70688 / 29.8 | element 7 |
| 14 | 49.849 | 1.007 | air |  |
| 15 | 63.547 | 4.857 | 1.743972 / 44.8 | element 8 |
| 16 | -104.53 | 33.469179 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0 | 3.4E-07 | -6.46E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.5 | mm | 0.202 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.255 | mm | 0.149 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- **Doubtful value** `bf` (calculated 33.4692): table 16 as printed gives f=50.53 but back focus
  33.47, not the printed 37.255; no single wrong value reconciles both.
