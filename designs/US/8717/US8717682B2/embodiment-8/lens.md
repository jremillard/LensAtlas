# Camera lens, 8 elements, 14.45 mm, f/2.58

- lens: US8717682B2/embodiment-8
- source: US8717682B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.45
- f_number: 2.58
- half_field_deg: 37.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 8 elements and 2 aspheric surfaces. The
focal length is 14.45 mm at f/2.58, with a half field of 37.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3842 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.6723 | 0.5 | 1.6968 / 55.5 | element 1 |
| 2 | 7.38 | 3.8497 | air |  |
| 3 | -60.5713 | 0.5 | 1.48749 / 70.4 | element 2 |
| 4 | 12.1857 | 2.1853 | 1.83481 / 42.7 | element 3 |
| 5 | -40.766 | 1.225 | air |  |
| 6 | infinity | 2.5 | air | stop |
| 7 | infinity | 0.7816 | air |  |
| 8 | -22.4209 | 1.4083 | 1.48749 / 70.4 | element 4 |
| 9 | -11.9289 | 1.3854 | air |  |
| 10 | -6.915 | 0.5 | 1.78472 / 25.7 | element 5 |
| 11 | 33.4568 | 3.4451 | 1.80359 / 40.8 | element 6 |
| 12 | -7.5805 | 2.6772 | air | asphere |
| 13 | 32.943 | 2.1261 | 1.67791 / 55.5 | element 7 |
| 14 | -55.6557 | 1.4 | air |  |
| 15 | -52.3953 | 0.7 | 1.684 / 31.3 | element 8, asphere |
| 16 | 572.1971 | 15.215001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.24E-04 | 1.37E-06 | -4.5E-09 | 7.24E-10 |
| 15 | 0 | 5.03E-05 | -9.57E-07 | 7.44E-09 | -4.21E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4499 | mm | 0.0578 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.215 | mm | 0.0609 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3842 deg | 10 | mm | 0.2 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
