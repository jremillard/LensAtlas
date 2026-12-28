# Miniature camera lens, 6 elements, 5.29 mm, f/2.2

- lens: US9733453B2/embodiment-8
- source: US9733453B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.29 mm at f/2.2, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.087 | 0.743 | 1.535 / 55.7 | element 1, asphere |
| 2 | 11.903 | 0.097 | air | asphere |
| 3 | infinity | -0.047 | air | stop |
| 4 | 2.928 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.837 | 0.342 | air | asphere |
| 6 | 4.144 | 0.379 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.202 | 0.611 | air | asphere |
| 8 | 16.443 | 0.329 | 1.544 / 55.9 | element 4, asphere |
| 9 | 103.606 | 0.3 | air | asphere |
| 10 | -1.441 | 0.555 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.724 | 0.05 | air | asphere |
| 12 | 1.671 | 0.84 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.619 | 0.7 | air | asphere |
| 14 | infinity | 0.23 | 1.517 / 64.2 |  |
| 15 | infinity | 1.073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.052837 | 2.8041E-03 | -6.6677E-04 | -2.4322E-04 | -2.0312E-04 | 4.8687E-05 | -1.1089E-04 | 0 |
| 2 | -0.94668 | -2.3222E-02 | 1.6633E-02 | -1.3221E-02 | 5.2374E-03 | -5.7527E-04 | -1.494E-04 | 0 |
| 4 | -1.5122 | -6.8809E-02 | 3.171E-02 | -8.0359E-03 | -3.8994E-03 | 7.2594E-03 | -2.2801E-03 | 0 |
| 5 | -3.63 | 5.6129E-03 | 4.3967E-03 | 6.4871E-03 | -3.2787E-03 | 2.0834E-03 | 0 | 0 |
| 6 | -26.033 | 1.577E-02 | -2.0481E-02 | 9.4949E-03 | -5.8495E-03 | 2.5421E-03 | -2.5135E-05 | 0 |
| 7 | -0.90029 | -3.3707E-02 | 3.5016E-03 | 5.7737E-04 | -4.3598E-03 | 2.7293E-03 | 0 | 0 |
| 8 | -5.2362 | -7.7652E-02 | -1.298E-02 | -9.1439E-03 | 1.0824E-03 | 1.9955E-03 | 7.8069E-04 | -3.9539E-04 |
| 9 | -1 | -2.3664E-02 | -2.7795E-02 | 6.2559E-03 | 1.0674E-03 | -3.348E-04 | -2.8716E-05 | 0 |
| 10 | -9.0208 | -1.6899E-02 | 2.6009E-03 | 5.378E-03 | -2.0378E-03 | -3.9073E-05 | 3.1019E-05 | 4.1488E-06 |
| 11 | -0.71677 | 1.4495E-02 | -6.2902E-03 | 3.2647E-03 | 4.2474E-04 | -9.1349E-05 | -3.4603E-05 | 4.7956E-06 |
| 12 | -7.1978 | -6.1583E-02 | 1.5541E-02 | -5.0315E-03 | 1.3597E-03 | -2.0268E-04 | 1.5114E-05 | -4.4886E-07 |
| 13 | -4.7664 | -3.7575E-02 | 6.9135E-03 | -1.2797E-03 | 1.6848E-04 | -1.4686E-05 | 7.447E-07 | -1.6293E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.26 | mm | 0.266 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.87 | mm | 0.287 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -52.21 | mm | 0.418 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.01 | mm | 0.168 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
