# Wide-angle lens, 7 elements, 4.893 mm, f/1.63

- lens: US12392992B2/embodiment-1
- source: US12392992B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.893
- f_number: 1.63
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Imaging
optical system and camera". It has 7 elements and 4 aspheric surfaces. The focal length is 4.893 mm
at f/1.63, with a half field of 64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3754 | 1.3259 | 1.81055 / 41.1 | element 1, asphere |
| 2 | 2.2547 | 2.6719 | air | asphere |
| 3 | -5.5191 | 3.4034 | 1.81055 / 41.1 | element 2, asphere |
| 4 | -5.9294 | 0.6098 | air | asphere |
| 5 | infinity | 0.5005 | air | stop |
| 6 | 24.0365 | 3.8309 | 1.61997 / 63.9 | element 3 |
| 7 | -8.9602 | 1.4071 | air |  |
| 8 | 26.156 | 3.7359 | 1.618 / 63.4 | element 4 |
| 9 | -6.1741 | 0.005 | 1.56732 / 42.8 | element 5 |
| 10 | -6.1741 | 0.6 | 1.92286 / 20.9 | element 6 |
| 11 | -24.8089 | 0.3 | air |  |
| 12 | 28.4077 | 2.8029 | 1.58913 / 61.3 | element 7 |
| 13 | -14.72 | 4.784227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.148365 | -5.11309E-03 | -1.57488E-04 | 1.70729E-05 | -5.38841E-07 |
| 2 | -2.49327 | 1.12935E-02 | -2.12019E-03 | 2.29147E-04 | -8.07885E-06 |
| 3 | -0.199929 | -1.78686E-03 | -7.58569E-05 | -5.95402E-07 | -8.54962E-07 |
| 4 | 0 | -1.08476E-04 | -4.76612E-06 | 2.43399E-07 | -1.53701E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8928 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.7845 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 64.0 deg | 4.0337 | mm | 0.0807 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The patent says its 'angle of view' and ω are the horizontal half angle of view, so the half field
  and image height are horizontal values, not diagonal.
