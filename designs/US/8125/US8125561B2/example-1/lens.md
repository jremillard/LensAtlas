# Zoom lens, 10 elements, 4.425 to 20.293 mm, f/3.73 to 5.55

- lens: US8125561B2/example-1
- source: US8125561B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.425 to 20.293
- f_number: 3.73 to 5.55
- half_field_deg: 36.51 to 7.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zooming optical system and electronic image
pickup apparatus using the same". It has 10 elements and 12 aspheric surfaces. The focal length is
4.425 to 20.293 mm at f/3.73 to 5.55, with a half field of 36.51 to 7.77 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.42534 | 3.7337 | 36.51 | 0.2 | 5.3825 | 3.34694 | 1.1807 | 0.95408 |
| 2 | 9.47561 | 4.9553 | 16.49 | 2.67951 | 2.90335 | 1.5992 | 1.26308 | 2.61745 |
| 3 | 20.29298 | 5.5498 | 7.77 | 5.48323 | 0.1 | 0.8 | 0.72923 | 3.95408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 85.3974 | 0.6 | 1.82918 / 24.06 | element 1 |
| 3 | 9.5867 | 1.2221 | air | asphere |
| 4 | infinity | 6 | 1.91048 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 8.6257 | 1.7832 | 1.59412 / 67.02 | element 2, asphere |
| 7 | -8.7914 | d7 | air | asphere |
| 8 | -8.5116 | 0.6 | 1.74678 / 49.34 | element 3, asphere |
| 9 | 2.6048 | 0.2922 | air | asphere |
| 10 | 3.4706 | 0.9153 | 1.63895 / 23.27 | element 4, asphere |
| 11 | 15.6941 | d11 | air | asphere |
| 12 | 9.9874 | 0.6212 | 1.53296 / 55.69 | element 5, asphere |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 3.5841 | 2.1753 | 1.53296 / 55.69 | element 6, asphere |
| 16 | -12.6232 | 0.2989 | air | asphere |
| 17 | 14.8979 | 1.3733 | 1.49846 / 81.54 | element 7 |
| 18 | -3.5926 | 1.8322 | 1.82918 / 24.06 | element 8 |
| 19 | -27.229 | d19 | air | asphere |
| 20 | -4.5358 | 0.5 | 1.83945 / 42.71 | element 9 |
| 21 | 7.1978 | d21 | air |  |
| 22 | 131.7049 | 2.0199 | 1.53296 / 55.69 | element 10 |
| 23 | -3.2968 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.3 | 1.51825 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -2.6653 | 9.8957E-04 | -4.6394E-06 | 0 |
| 6 | -1.4021 | 3.908E-04 | -7.6021E-06 | 0 |
| 7 | -0.243 | 5.6987E-04 | -6.0011E-06 | 0 |
| 8 | 6.0552 | 7.4503E-04 | -8.9224E-05 | 3.023E-05 |
| 9 | -3.439 | 1.0196E-02 | -7.2796E-04 | -1.026E-04 |
| 10 | -2.8336 | -1.7718E-03 | 2.0966E-03 | -3.2212E-04 |
| 11 | 10 | -3.6624E-03 | 7.5573E-04 | -3.5997E-05 |
| 12 | -0.0803 | -4.3727E-04 | 6.1016E-06 | 0 |
| 15 | -0.7845 | 1.5174E-03 | 8.7073E-05 | -9.7159E-06 |
| 16 | -4.05 | 5.2919E-04 | -1.2661E-04 | -8.2475E-06 |
| 19 | 10 | 5.0326E-03 | 2.7641E-04 | 1.8485E-04 |
| 23 | -4.2859 | -3.3025E-03 | 6.7681E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42534 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80336 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.51 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.47561 | mm | 0.0379 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.80336 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.29298 | mm | 0.0812 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.80336 | mm | 0.0101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 0.790187): the patent prints one BF (0.80336) for all zoom
  positions; the table gives 0.790 at this one.
- Index: the patent says that the index is at the d line, but 8 of the 9 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.49846 is the glass or plastic with 1.49700 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
