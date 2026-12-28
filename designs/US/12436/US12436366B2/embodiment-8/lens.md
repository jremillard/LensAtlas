# Camera lens, 5 elements, 14.52 mm, f/3.16

- lens: US12436366B2/embodiment-8
- source: US12436366B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.52
- f_number: 3.16
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 14.52 mm at f/3.16, with a half field of 13.7 degrees.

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
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.71 | air | stop |
| 2 | 3.589 | 1.265 | 1.545 / 56.1 | element 1, asphere |
| 3 | -10.4405 | 0.337 | air | asphere |
| 4 | -2.6107 | 0.632 | 1.637 / 22.8 | element 2, asphere |
| 5 | -59.0287 | 0.519 | air | asphere |
| 6 | 2.6725 | 0.61 | 1.686 / 18.4 | element 3, asphere |
| 7 | 3.9401 | 0.63 | air | asphere |
| 8 | infinity | 0.169 | air |  |
| 9 | 16.1998 | 0.2 | 1.587 / 28.3 | element 4, asphere |
| 10 | 14.9242 | 1.24 | air | asphere |
| 11 | -22.2977 | 0.287 | 1.54 / 50.8 | element 5, asphere |
| 12 | 48.9343 | -0.31 | air | asphere |
| 13 | infinity | 1.81 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 5.899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15347 | -1.7526911E-03 | 6.5721197E-04 | -2.5764545E-04 | -5.6771811E-05 | 3.8744711E-05 | -6.8176899E-06 | 3.6457157E-07 |
| 3 | -10.6277 | 1.6089106E-02 | 1.2620124E-03 | -6.4127825E-03 | 3.3658062E-03 | -8.1760558E-04 | 9.4978898E-05 | -4.2423463E-06 |
| 4 | -2.55169 | 8.0848734E-02 | -4.9832036E-02 | 2.02891E-02 | -5.4328365E-03 | 9.6908407E-04 | -1.1964012E-04 | 9.644157E-06 |
| 5 | 0 | 5.0677695E-02 | -4.1616335E-02 | 2.1962404E-02 | -7.2966694E-03 | 1.4542911E-03 | -1.6031738E-04 | 7.5378587E-06 |
| 6 | -0.442167 | -1.7207938E-02 | -3.437703E-03 | 7.4813501E-03 | -4.6782749E-03 | 1.5482496E-03 | -2.4238867E-04 | 1.4143139E-05 |
| 7 | 2.66976 | -2.4473016E-02 | 7.7254538E-03 | -2.1741697E-03 | -8.9110841E-04 | 6.7395134E-04 | -6.7932914E-05 | -8.0526828E-06 |
| 9 | 64.3977 | -4.0768083E-02 | 3.7036162E-02 | -6.0313717E-04 | -2.467641E-02 | 2.144179E-02 | -8.2570412E-03 | 1.5340351E-03 |
| 10 | 55.528 | -2.62327E-02 | 2.749961E-02 | 1.7130749E-02 | -4.2287277E-02 | 3.2309589E-02 | -1.2053153E-02 | 2.2027186E-03 |
| 11 | 0 | -5.3107346E-02 | 2.3460908E-02 | -1.4350156E-02 | 6.4045035E-03 | -1.3261156E-03 | -9.1330729E-06 | 4.3187049E-05 |
| 12 | 0 | -5.1597113E-02 | 2.7027375E-02 | -2.1913033E-02 | 1.3387863E-02 | -5.1920498E-03 | 1.2075635E-03 | -1.5599062E-04 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | -3.6685797E-07 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 9 | -1.1340899E-04 |
| 10 | -1.5836517E-04 |
| 11 | -4.2190842E-06 |
| 12 | 8.7044E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.52 | mm | 0.0581 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.13 | mm | 0.081 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -342.64 | mm | 2.74 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.31 | mm | 0.226 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
