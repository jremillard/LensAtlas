# Wide-angle lens, 15 elements, 24.579 mm, f/2.57

- lens: US12754396B2/example-5
- source: US12754396B2
- example: Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.579
- f_number: 2.57
- half_field_deg: 49.08
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 15 elements and 8 aspheric
surfaces. The focal length is 24.579 mm at f/2.57, with a half field of 49.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.0777 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.2993 | 1.5 | 1.70154 / 41.1 | element 1 |
| 2 | 18.6934 | 5.2143 | air |  |
| 3 | 28.0612 | 1.5 | 1.4971 / 81.6 | element 2, asphere |
| 4 | 17.5589 | 9.7611 | air | asphere |
| 5 | -173.5656 | 2.9204 | 1.497 / 81.6 | element 3 |
| 6 | 27.7368 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 27.7368 | 10 | 1.85883 / 30 | element 5 |
| 8 | 2347.7072 | 7.4861 | air |  |
| 9 | -44.0555 | 1.1 | 1.92119 / 24 | element 6 |
| 10 | 46.966 | 0.3 | air |  |
| 11 | 30.365 | 10 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -66.5231 | 1.606 | air | asphere |
| 13 | infinity | 0.3 | air | stop |
| 14 | 39.3978 | 1.2 | 1.8042 / 46.5 | element 8 |
| 15 | 20.8583 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 20.8583 | 7.6514 | 1.55032 / 75.5 | element 10 |
| 17 | -23.6634 | 0.869 | air |  |
| 18 | 77.3835 | 4.4953 | 1.98612 / 16.5 | element 11 |
| 19 | -281.7027 | 0.8279 | air |  |
| 20 | -149.208 | 1.5914 | 1.68948 / 31 | element 12, asphere |
| 21 | 27.1805 | 8.9473 | air | asphere |
| 22 | 75.4137 | 7.4976 | 1.497 / 81.6 | element 13 |
| 23 | -30.1271 | 3.5237 | air |  |
| 24 | -101.2535 | 3 | 1.85451 / 25.2 | element 14 |
| 25 | 47.5704 | 1.6736 | air |  |
| 26 | 79.3834 | 7.8791 | 1.4971 / 81.6 | element 15, asphere |
| 27 | -154.5118 | 15.8 | air | asphere |
| 28 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.63543E-05 | -2.76476E-07 | 8.71329E-10 | -1.26754E-12 | 0 |
| 4 | 0 | 3.76682E-05 | -2.99795E-07 | 2.37778E-10 | 2.19791E-12 | -1.01361E-14 |
| 11 | 0 | -2.07198E-06 | 2.14441E-08 | 1.82032E-10 | -2.61081E-12 | 7.15593E-15 |
| 12 | 0 | 2.32573E-05 | 2.05519E-08 | 6.45729E-10 | -4.68102E-12 | 1.08705E-14 |
| 20 | 0 | -7.12206E-06 | 8.13995E-08 | -4.60553E-10 | 9.00798E-13 | 0 |
| 21 | 0 | -4.97272E-06 | 7.86253E-08 | -4.40131E-10 | 6.96357E-13 | 0 |
| 26 | 0 | -4.16079E-06 | -3.92057E-08 | 1.11311E-10 | -1.89097E-13 | 0 |
| 27 | 0 | 1.40928E-05 | -3.61994E-08 | 6.91797E-11 | -7.15666E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5794 | mm | 0.0983 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.0777 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
