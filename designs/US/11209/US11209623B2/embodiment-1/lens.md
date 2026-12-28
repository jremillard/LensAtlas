# Miniature camera lens, 6 elements, 3.611 mm, f/2.05

- lens: US11209623B2/embodiment-1
- source: US11209623B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.611
- f_number: 2.05
- half_field_deg: 41.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.611 mm at f/2.05, with a half field
of 41.79 degrees.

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
- Half field: 41.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop in the patent, stop |
| 2 | 2.369 | 0.248 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.706 | 0.03 | air | 2 in the patent, asphere |
| 4 | 3.029 | 0.554 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.657 | 0.035 | air | 4 in the patent, asphere |
| 6 | 4.479 | 0.294 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.228 | 0.462 | air | 6 in the patent, asphere |
| 8 | -3.218 | 0.23 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -8.368 | 0.214 | air | 8 in the patent, asphere |
| 10 | -7.666 | 0.655 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.048 | 0.466 | air | 10 in the patent, asphere |
| 12 | -33.299 | 0.307 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.265 | 0.837 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0665 | -7.6843E-02 | -2.3618E-01 | 5.4197E-01 | -2.6659E-01 | -1.7884E+00 | 3.2385E+00 | -1.6071E+00 |
| 3 | -4.6593 | -1.2911E-01 | -2.1771E-02 | -3.3791E-02 | -3.2986E-02 | 8.9079E-02 | 1.4678E-01 | -1.7933E-01 |
| 4 | 2.9002 | -1.5226E-02 | 4.8686E-02 | -7.4883E-02 | 1.1878E-01 | 3.9784E-02 | -1.2502E-01 | 3.5256E-02 |
| 5 | 0.91508 | 1.8585E-02 | -4.8519E-02 | 4.1861E-02 | 2.1102E-02 | 3.8529E-03 | -5.4719E-02 | 4.1275E-02 |
| 6 | 0 | -6.0329E-02 | -8.3424E-02 | 4.5831E-02 | 3.2186E-02 | -1.269E-02 | -1.0556E-01 | 1.0191E-01 |
| 7 | -5.1069 | 2.7036E-03 | -4.3754E-02 | 2.4899E-02 | 3.277E-02 | -2.6988E-02 | -5.1563E-02 | 3.5794E-02 |
| 8 | 3.3374 | -1.9167E-01 | 1.8047E-02 | 4.1822E-02 | 1.875E-02 | 4.209E-02 | 6.3625E-02 | -1.0137E-01 |
| 9 | 0 | -2.4148E-01 | 6.2047E-03 | 1.9198E-02 | 2.0839E-02 | 1.3792E-02 | 1.8975E-03 | -1.8557E-03 |
| 10 | 33.823 | -6.838E-02 | -7.3308E-02 | 2.8357E-02 | 2.0987E-03 | -4.9209E-03 | 2.556E-03 | -2.9641E-03 |
| 11 | -3.1686 | -5.3643E-02 | 1.3316E-02 | -2.1518E-03 | -5.1425E-03 | 5.1999E-04 | 6.5166E-04 | 1.47E-05 |
| 12 | 0 | -5.233E-02 | 1.277E-02 | -1.2952E-03 | 7.6942E-05 | -3.1942E-06 | -1.6699E-07 | 2.6496E-08 |
| 13 | -6.9435 | -4.4436E-02 | 8.8704E-03 | -1.3342E-03 | 9.3832E-05 | -1.0888E-06 | -3.6856E-07 | 2.2603E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.611 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.79 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
