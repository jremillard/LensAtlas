# Miniature camera lens, 6 elements, 3.534 mm, f/2.2

- lens: US10871636B2/embodiment-1
- source: US10871636B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.534
- f_number: 2.2
- half_field_deg: 39.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.534 mm at f/2.2, with a half field of
39.21 degrees.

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
- Half field: 39.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.798 | 0.205 | 1.671 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.148 | 0.059 | air | 2 in the patent, asphere |
| 4 | 1.777 | 0.272 | 1.721 / 34.71 | 3 in the patent, element 2, asphere |
| 5 | 4.112 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.282 | 0.456 | 1.545 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 51.438 | 0.564 | air | 6 in the patent, asphere |
| 8 | -7.482 | 0.442 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.255 | 0.365 | air | 8 in the patent, asphere |
| 10 | -0.649 | 0.213 | 1.717 / 29.52 | 9 in the patent, element 5, asphere |
| 11 | -0.954 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.472 | 0.932 | 1.535 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.469 | 0.821 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.7173 | -1.7645E-01 | 2.2119E-01 | -1.5105E-01 | -2.1451E-02 | 1.1127E-01 | 1.3762E-01 | -1.9456E-01 |
| 3 | -3.166 | -1.8717E-01 | 2.1969E-01 | -5.2952E-02 | -3.1274E-01 | 1.7289E-01 | 6.6484E-01 | -6.0512E-01 |
| 4 | 2.4032 | -1.1914E-01 | 1.1825E-01 | -1.7649E-01 | -8.4796E-02 | -8.7722E-03 | -6.506E-02 | 2.3159E-02 |
| 5 | -111.06 | 1.7117E-01 | 3.0121E-02 | 4.5702E-02 | -6.965E-03 | -3.2272E-01 | -3.1706E-01 | 5.5084E-01 |
| 6 | 1.7308 | -1.0127E-01 | 2.5775E-01 | -2.736E-01 | -5.7635E-02 | 1.0594E-01 | 2.062E-01 | -3.1589E-01 |
| 7 | 120 | -9.3839E-02 | -1.9933E-02 | -5.9439E-02 | -4.9561E-02 | 1.0058E-01 | 7.4811E-02 | -1.7321E-01 |
| 8 | -99.042 | -1.2218E-01 | -1.5502E-02 | -1.1672E-02 | -6.0766E-02 | 3.2468E-02 | 6.8803E-02 | -4.7338E-02 |
| 9 | 2.8729 | -6.8843E-02 | 1.6015E-02 | -4.0383E-03 | -1.4223E-02 | 1.6505E-02 | 1.8757E-02 | -2.7364E-03 |
| 10 | -3.1929 | -1.143E-01 | -2.1045E-02 | -1.8405E-02 | 1.157E-02 | 1.0048E-02 | -1.7486E-03 | -2.9274E-03 |
| 11 | -3.5118 | -2.2103E-02 | -1.7041E-02 | 6.94E-03 | 3.2361E-03 | 1.3588E-03 | 6.3065E-04 | -3.1203E-04 |
| 12 | -11.941 | -1.0459E-01 | 1.6576E-02 | 6.3614E-04 | 1.6243E-05 | -2.48E-05 | -1.6377E-05 | 2.7928E-06 |
| 13 | -4.8043 | -5.282E-02 | 1.1792E-02 | -1.8918E-03 | 1.2548E-04 | 4.8514E-07 | -6.2244E-07 | 2.0243E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.534 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.21 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
