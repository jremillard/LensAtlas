# Wide-angle lens, 6 elements, 3.216 mm, f/2

- lens: US11237359B2/embodiment-3
- source: US11237359B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.216
- f_number: 2
- half_field_deg: 45.09
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.216 mm at f/2, with a half field of 45.09
degrees.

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
- Half field: 45.095 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.921 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.223 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.358 | 0.407 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 10.864 | 0.191 | air | 4 in the patent, asphere |
| 6 | 4.485 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 4.497 | 0.313 | air | 6 in the patent, asphere |
| 8 | -3.888 | 0.429 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.905 | 0.202 | air | 8 in the patent, asphere |
| 10 | -0.759 | 0.286 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.192 | 0.039 | air | 10 in the patent, asphere |
| 12 | 1.018 | 0.888 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.096 | 0.946 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.56549 | -6.2749E-02 | 5.7227E-02 | -2.1755E-01 | 6.7911E-02 | 1.5008E-01 | -9.3811E-03 | -1.714E-01 |
| 3 | 2.0385 | -1.0435E-03 | 2.5061E-02 | -3.1534E-01 | -1.137E-01 | 4.1172E-01 | 3.9929E-01 | -6.4991E-01 |
| 4 | 0.80215 | 4.7716E-02 | 2.0582E-02 | -2.156E-01 | -1.186E-01 | 1.834E-01 | 3.4084E-01 | -2.9974E-01 |
| 5 | 0 | -1.1531E-01 | 4.4163E-02 | -2.4354E-01 | 8.8294E-02 | 1.5984E-01 | -1.9582E-01 | 1.9822E-01 |
| 6 | -12.4 | -1.2678E-01 | -5.2546E-02 | -1.4956E-01 | -2.8228E-02 | 1.7841E-01 | 3.4523E-01 | -2.7881E-01 |
| 7 | 6.0125 | -4.4011E-02 | -9.5683E-02 | -8.0157E-03 | 6.2072E-02 | 2.8491E-02 | -1.9912E-02 | -1.042E-02 |
| 8 | 0 | -1.3053E-01 | 2.2191E-02 | 1.3246E-02 | -1.8613E-02 | 1.6046E-02 | 1.0514E-01 | -9.4981E-02 |
| 9 | 1.4436 | -1.3841E-01 | 4.8029E-02 | 2.3393E-02 | 5.8458E-03 | 1.1086E-02 | 6.6187E-03 | 2.5035E-03 |
| 10 | -5.7291 | -2.4734E-02 | -6.6046E-03 | 4.8423E-03 | -5.6706E-04 | -3.9309E-03 | -1.8909E-03 | -3.1375E-04 |
| 11 | -4.9271 | 4.0231E-02 | -1.8561E-02 | -1.5285E-03 | 1.9107E-04 | 2.0843E-04 | 8.7551E-05 | -6.0264E-06 |
| 12 | -6.9338 | -7.4716E-02 | 1.106E-02 | 1.2244E-04 | -4.7911E-05 | -5.1424E-06 | -1.9705E-06 | 3.2508E-07 |
| 13 | -4.339 | -3.9656E-02 | 6.8251E-03 | -9.4904E-04 | 5.3614E-05 | -4.5068E-07 | -6.9193E-08 | 4.6268E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.216 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.095 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
