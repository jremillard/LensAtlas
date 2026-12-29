# Miniature camera lens, 5 elements, 3.28 mm

- lens: US9170403B2/example-10
- source: US9170403B2
- example: Example 10, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.23
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.28 mm.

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
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.60742 | 0.332 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 5.14112 | 0.287 | air | asphere |
| 4 | 48.43087 | 0.326 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.56748 | 0.134 | air | asphere |
| 6 | 2.07948 | 0.329 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 2.42852 | 0.261 | air | asphere |
| 8 | 6.25993 | 0.508 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.82654 | 0.905 | air | asphere |
| 10 | -2.32823 | 0.353 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 3.04319 | 0.38 | air | asphere |
| 12 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.212828 | -1.972E-02 | 1.74886E-01 | -9.23747E-01 | 2.70682E+00 | -4.82987E+00 | 4.76477E+00 | -2.17217E+00 |
| 3 | 20.0132 | -4.83421E-03 | -6.53693E-02 | -4.28517E-02 | -2.57307E-01 | 7.97305E-01 | -1.05394E+00 | 3.04954E-01 |
| 4 | 3.00001 | 5.95351E-02 | -9.51243E-01 | 4.35784E+00 | -1.32903E+01 | 2.31812E+01 | -2.24636E+01 | 1.04903E+01 |
| 5 | -24.0298 | 8.05309E-02 | -1.08441E+00 | 3.53342E+00 | -7.156E+00 | 9.1796E+00 | -7.41635E+00 | 3.66355E+00 |
| 6 | -16.3648 | -1.48095E-02 | -3.18308E-01 | -1.11446E-01 | 2.59091E+00 | -5.56902E+00 | 4.98651E+00 | -1.74233E+00 |
| 7 | -0.06884 | -1.46539E-01 | 3.7559E-01 | -2.9345E+00 | 7.59209E+00 | -1.03648E+01 | 7.92363E+00 | -3.34864E+00 |
| 8 | 6.66975 | 1.64535E-02 | -4.05098E-01 | 8.24739E-01 | -1.65939E+00 | 2.23806E+00 | -1.63167E+00 | 5.05842E-01 |
| 9 | -6.6503 | 2.69419E-02 | -1.56533E-01 | -2.69217E-01 | 1.12715E+00 | -1.79314E+00 | 1.60756E+00 | -7.20757E-01 |
| 10 | -3.88324 | 1.91997E-01 | -7.49731E-01 | 5.92096E-01 | -6.85233E-02 | -1.45969E-01 | 1.06027E-01 | -3.28986E-02 |
| 11 | -7 | 1.61954E-01 | -5.83937E-01 | 5.42837E-01 | -2.04071E-01 | -7.13147E-03 | 3.16763E-02 | -1.00401E-02 |

| surface | A10 |
|---|---|
| 2 | 7.3894E-02 |
| 3 | 3.44287E-02 |
| 4 | -1.43772E+00 |
| 5 | -8.46426E-01 |
| 6 | 8.80063E-02 |
| 7 | 6.39841E-01 |
| 8 | -4.41133E-02 |
| 9 | 1.22997E-01 |
| 10 | 3.99307E-03 |
| 11 | 1.06901E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.59 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
