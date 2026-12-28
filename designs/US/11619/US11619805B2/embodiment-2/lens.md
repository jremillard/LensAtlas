# Miniature camera lens, 6 elements, 5.46 mm, f/1.9

- lens: US11619805B2/embodiment-2
- source: US11619805B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 1.9
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.46 mm at f/1.9, with a half field of
39.41 degrees.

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
- Half field: 39.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.546 | air | stop in the patent, stop |
| 2 | 1.975 | 0.836 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.391 | 0.102 | air | 2 in the patent, asphere |
| 4 | 5.115 | 0.25 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.186 | 0.611 | air | 4 in the patent, asphere |
| 6 | 35.464 | 0.342 | 1.5835 / 30.27 | 5 in the patent, element 3, asphere |
| 7 | 23.458 | 0.34 | air | 6 in the patent, asphere |
| 8 | -10.546 | 0.705 | 1.5661 / 37.71 | 7 in the patent, element 4, asphere |
| 9 | -10.386 | 0.08 | air | 8 in the patent, asphere |
| 10 | 5.342 | 0.494 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 10.51 | 0.648 | air | 10 in the patent, asphere |
| 12 | 3.261 | 0.9 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.778 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.379 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80273 | 6.2272E-03 | 4.9519E-02 | -1.2861E-01 | 1.9606E-01 | -1.8144E-01 | 1.0452E-01 | -3.6998E-02 |
| 3 | 0 | -5.3088E-02 | 6.1537E-02 | -8.4768E-02 | 1.0991E-01 | -1.0064E-01 | 5.6808E-02 | -1.8552E-02 |
| 4 | 0 | -6.3894E-02 | 2.4318E-02 | 1.3018E-01 | -3.1584E-01 | 4.2198E-01 | -3.5571E-01 | 1.8467E-01 |
| 5 | 0 | -3.5054E-02 | 1.1782E-01 | -2.955E-01 | 6.7895E-01 | -9.6764E-01 | 8.6145E-01 | -4.7354E-01 |
| 6 | 0 | -9.6992E-02 | 1.0686E-01 | -3.0635E-01 | 5.9211E-01 | -7.4934E-01 | 5.9623E-01 | -2.863E-01 |
| 7 | 0 | -1.0356E-01 | 1.2527E-03 | 1.4749E-01 | -3.2985E-01 | 3.8615E-01 | -2.7018E-01 | 1.1367E-01 |
| 8 | 0 | -1.1298E-01 | 7.4742E-02 | -2.9097E-02 | 2.0174E-02 | -1.4349E-02 | 6.2169E-03 | -1.5252E-03 |
| 9 | 0 | -3.9197E-01 | 5.5737E-01 | -4.9712E-01 | 2.9737E-01 | -1.1744E-01 | 2.9916E-02 | -4.6972E-03 |
| 10 | 0 | -3.1545E-01 | 4.8788E-01 | -4.4655E-01 | 2.5991E-01 | -1.0017E-01 | 2.547E-02 | -4.1102E-03 |
| 11 | 0 | -5.8325E-02 | 8.0208E-02 | -6.3584E-02 | 2.9028E-02 | -8.3331E-03 | 1.5286E-03 | -1.7383E-04 |
| 12 | -1 | -1.3075E-01 | 5.6906E-02 | -2.02E-02 | 4.8788E-03 | -7.4415E-04 | 7.081E-05 | -4.0915E-06 |
| 13 | -5.2855 | -4.4619E-02 | 1.5464E-02 | -4.2819E-03 | 8.1072E-04 | -1.0511E-04 | 9.1241E-06 | -4.9915E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.4317E-03 | -6.6315E-04 |
| 3 | 3.0991E-03 | -1.9574E-04 |
| 4 | -5.3339E-02 | 6.5207E-03 |
| 5 | 1.506E-01 | -2.1381E-02 |
| 6 | 7.615E-02 | -8.6546E-03 |
| 7 | -2.6443E-02 | 2.6032E-03 |
| 8 | 1.9566E-04 | -1.0121E-05 |
| 9 | 4.1114E-04 | -1.5272E-05 |
| 10 | 3.8092E-04 | -1.5398E-05 |
| 11 | 1.1145E-05 | -3.0713E-07 |
| 12 | 1.3173E-07 | -1.8173E-09 |
| 13 | 1.5377E-08 | -2.0206E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.41 deg | 4.595 | mm | 0.0919 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 4.45775): chief ray at the printed half field gives 4.46 mm,
  not 4.595; table and half field are as printed, probably the patent's data.
