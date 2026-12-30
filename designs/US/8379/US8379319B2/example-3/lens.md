# Zoom lens, 10 elements, 5.46 to 52.49 mm, f/3.65 to 5.79

- lens: US8379319B2/example-3
- source: US8379319B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.46 to 52.49
- f_number: 3.65 to 5.79
- half_field_deg: 38.24 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 5.46 to
52.49 mm at f/3.65 to 5.79, with a half field of 38.24 to 4.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.46 | 3.65 | 38.24 | 0.95 | 10.4246 | 4.4 | 3.6741 | 0.590452 |
| 2 | 20.47 | 4.8 | 11.16 | 13.2396 | 1.7876 | 3.8191 | 9.6765 | 0.672936 |
| 3 | 52.49 | 5.79 | 4.35 | 21.5 | 0.7 | 14.6 | 3.1145 | 0.606138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.3182 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 29.7434 | 2.9 | 1.49782 / 82.56 | element 2 |
| 3 | -450.1867 | 0.1 | air |  |
| 4 | 21.8357 | 2.3 | 1.729157 / 54.68 | element 3 |
| 5 | 54.6834 | d5 | air |  |
| 6 | 50.116 | 0.9 | 1.85135 / 40.04 | element 4, asphere |
| 7 | 5.3592 | 2.8 | air | asphere |
| 8 | -16.5814 | 0.7 | 1.816 / 46.62 | element 5 |
| 9 | 15.7831 | 0.4 | air |  |
| 10 | 11.4902 | 1.3 | 1.94595 / 17.98 | element 6 |
| 11 | 141.4044 | d11 | air |  |
| 12 | infinity | 0.5 | air |  |
| 13 | 6.0688 | 2.3 | 1.59252 / 67.87 | element 7, stop, asphere |
| 14 | -11.6511 | 0.6 | air |  |
| 15 | 6.7947 | 1.6 | 1.696797 / 55.53 | element 8 |
| 16 | -10.0461 | 0.5 | 1.85026 / 32.35 | element 9 |
| 17 | 3.9754 | d17 | air |  |
| 18 | 9.8672 | 2.3 | 1.48749 / 70.45 | element 10 |
| 19 | -36.496 | d19 | air |  |
| 20 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.39 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.564E-04 | -2.532E-06 | 0 | 0 |
| 7 | -0.3383 | 6.0956E-04 | 4.5135E-05 | -1.2794E-06 | 1.2452E-07 |
| 13 | -0.8502 | -4.3426E-04 | -2.927E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.46 | mm | 0.0218 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.1226 | mm | 0.0205 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.24 deg, position 1 | 4.05 | mm | 0.081 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 20.47 | mm | 0.0819 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.20722 | mm | 0.0448 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 52.49 | mm | 0.21 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.57834 | mm | 0.0262 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
