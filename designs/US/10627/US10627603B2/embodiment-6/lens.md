# Miniature camera lens, 6 elements, 7.49 mm, f/2.29

- lens: US10627603B2/embodiment-6
- source: US10627603B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 2.29
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.49 mm at f/2.29, with a half field of 21.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.774 | air | stop |
| 2 | 2.137 | 0.786 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.489 | 0.327 | air | asphere |
| 4 | 18.877 | 0.414 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.265 | 0.288 | air | asphere |
| 6 | -31.104 | 0.22 | 1.669 / 19.5 | element 3, asphere |
| 7 | 4.384 | 1.94 | air | asphere |
| 8 | 16.578 | 0.665 | 1.65 / 21.5 | element 4, asphere |
| 9 | -26.935 | 0.156 | air | asphere |
| 10 | 49.744 | 0.22 | 1.534 / 55.9 | element 5, asphere |
| 11 | 2.596 | 0.35 | air | asphere |
| 12 | 2.303 | 0.346 | 1.669 / 19.5 | element 6, asphere |
| 13 | 2.755 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 1.012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.06349 | -1.6453E-03 | 1.2902E-03 | 1.1372E-04 | -3.1875E-05 | 4.4192E-05 | 0 | 0 |
| 3 | -8.9813 | 1.2658E-03 | 7.779E-03 | -1.3926E-03 | 2.6493E-04 | -8.9443E-05 | 0 | 0 |
| 4 | 4.8279 | -5.4437E-03 | 1.6207E-02 | -8.7291E-03 | 2.0942E-03 | -4.9877E-04 | 8.3949E-05 | 0 |
| 5 | -32.331 | 1.6431E-02 | -9.008E-03 | 2.2109E-03 | -8.3294E-04 | 3.2274E-04 | -3.8945E-05 | 0 |
| 6 | -89.657 | 2.9887E-02 | -7.0123E-02 | 7.1515E-02 | -4.0006E-02 | 1.302E-02 | -2.0142E-03 | 0 |
| 7 | -0.31584 | 1.2071E-02 | -3.9322E-02 | 4.6274E-02 | -1.8329E-02 | 2.8713E-03 | 0 | 0 |
| 8 | 90 | -3.3051E-02 | 8.964E-03 | -1.0605E-02 | 3.6016E-03 | -7.1092E-04 | 0 | 0 |
| 9 | -47.778 | -2.5931E-02 | -3.3878E-02 | 3.5537E-02 | -1.9564E-02 | 5.474E-03 | -7.9429E-04 | 5.0555E-05 |
| 10 | -90 | -8.0791E-02 | -8.3857E-02 | 9.9618E-02 | -4.6568E-02 | 1.0617E-02 | -1.0365E-03 | 2.267E-05 |
| 11 | -9.2444 | -9.1389E-02 | 2.8831E-02 | -7.6174E-03 | 1.9115E-03 | -4.0597E-04 | 5.8258E-05 | -3.7664E-06 |
| 12 | -4.4358 | -1.5041E-01 | 1.0248E-01 | -5.1324E-02 | 1.4357E-02 | -2.2166E-03 | 1.8133E-04 | -6.2423E-06 |
| 13 | -10.087 | -1.148E-01 | 6.5741E-02 | -2.7661E-02 | 6.5049E-03 | -7.9436E-04 | 4.247E-05 | -4.448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.03 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.95 | mm | 0.0476 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.7 | mm | 0.0696 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.87 | mm | 0.127 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.07 | mm | 0.129 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
