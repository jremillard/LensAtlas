# Miniature camera lens, 5 elements, 3.37 mm

- lens: US9170403B2/example-11
- source: US9170403B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.29
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.37 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.47495 | 0.304 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 4.67568 | 0.281 | air | asphere |
| 4 | 50.64056 | 0.251 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.15412 | 0.221 | air | asphere |
| 6 | 2.72195 | 0.425 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 2.64394 | 0.228 | air | asphere |
| 8 | 1.88715 | 0.232 | 1.54488 / 54.87 | element 4, asphere |
| 9 | 3.41556 | 0.453 | air | asphere |
| 10 | 1.32287 | 0.715 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 0.96345 | 0.686 | air | asphere |
| 12 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.103465 | -9.88641E-03 | 1.11609E-01 | -7.50053E-01 | 2.50501E+00 | -4.49147E+00 | 3.56952E+00 | -1.68512E-01 |
| 3 | 20.1757 | 9.52956E-03 | -1.54771E-01 | 1.27964E-01 | -3.57145E-01 | 7.43929E-01 | -1.3874E+00 | 1.35012E+00 |
| 4 | -119.248 | 6.80263E-02 | -1.19389E+00 | 4.7913E+00 | -1.36167E+01 | 2.30965E+01 | -2.23672E+01 | 1.14086E+01 |
| 5 | -24.3915 | 1.44684E-01 | -1.42633E+00 | 4.09397E+00 | -7.78151E+00 | 9.48406E+00 | -7.19698E+00 | 3.71669E+00 |
| 6 | -16.5828 | 4.69063E-02 | -3.89385E-01 | -7.78566E-02 | 2.57858E+00 | -5.68732E+00 | 4.97355E+00 | -1.45745E+00 |
| 7 | 0.10695 | -2.30069E-01 | 7.27444E-01 | -3.42312E+00 | 7.94825E+00 | -1.0382E+01 | 7.80246E+00 | -3.42859E+00 |
| 8 | 1.30082 | -3.39687E-01 | -3.0593E-01 | 7.97371E-01 | -1.67446E+00 | 2.55087E+00 | -1.77538E+00 | 1.8845E-01 |
| 9 | -6.29345 | -3.76088E-01 | -2.68967E-01 | 2.65203E-02 | 1.22084E+00 | -1.88887E+00 | 1.54781E+00 | -6.95259E-01 |
| 10 | -3.30396 | 4.35783E-04 | -8.39171E-01 | 6.63581E-01 | -5.24603E-02 | -1.50354E-01 | 1.01801E-01 | -3.38581E-02 |
| 11 | -3.16101 | 1.20334E-03 | -4.44489E-01 | 4.91711E-01 | -1.99449E-01 | -5.15052E-03 | 3.15914E-02 | -1.02985E-02 |

| surface | A10 |
|---|---|
| 2 | -1.08434E+00 |
| 3 | -6.85576E-01 |
| 4 | -2.18276E+00 |
| 5 | -1.02447E+00 |
| 6 | -7.70742E-02 |
| 7 | 7.32922E-01 |
| 8 | 1.37227E-01 |
| 9 | 1.28082E-01 |
| 10 | 4.74833E-03 |
| 11 | 1.10339E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.95 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
