# Miniature camera lens, 8 elements, 5.39 mm, f/2.22

- lens: US12693502B2/embodiment-8
- source: US12693502B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.22
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing system lens
assembly, imaging apparatus and electronic device". It has 8 elements and 12 aspheric surfaces. The
focal length is 5.39 mm at f/2.22, with a half field of 43.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2871 | 1.657 | 1.673 / 32.2 | element 1 |
| 2 | 3.6762 | 2.762 | air |  |
| 3 | 6.7033 | 2.085 | 1.72 / 50.4 | element 2 |
| 4 | -22.0256 | 0.517 | air |  |
| 5 | infinity | 0.01 | air |  |
| 6 | 7.4085 | 0.549 | 1.544 / 56 | element 3, asphere |
| 7 | 7.4971 | 0.386 | air | asphere |
| 8 | infinity | 0.377 | air | stop |
| 9 | -10.8995 | 0.265 | 1.639 / 23.5 | element 4, asphere |
| 10 | 35.1206 | 0.244 | air | asphere |
| 11 | infinity | -0.18 | air |  |
| 12 | 5.2814 | 1.139 | 1.544 / 56 | element 5, asphere |
| 13 | -7.0675 | 0.498 | air | asphere |
| 14 | 22.0473 | 0.4 | 1.639 / 23.5 | element 6, asphere |
| 15 | 8.9049 | 0.485 | air | asphere |
| 16 | 3.8699 | 0.95 | 1.544 / 56 | element 7, asphere |
| 17 | 13.4424 | 1.591 | air | asphere |
| 18 | -21.7391 | 0.4 | 1.66 / 20.4 | element 8, asphere |
| 19 | 3.9711 | 0.4 | air | asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 |  |
| 21 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 3.01097 | -1.2235981E-02 | 3.8384272E-03 | -5.6238145E-03 | 5.8501269E-03 | -3.595143E-03 | 1.3380112E-03 | -2.6636891E-04 |
| 7 | -7.44146 | -1.5430425E-02 | 4.2920832E-05 | -6.2831028E-05 | 8.0138451E-04 | -6.9200471E-04 | 6.7122636E-04 | -5.6080946E-04 |
| 9 | 9.12857 | -2.7566489E-02 | -9.4903502E-05 | -3.8324401E-02 | 1.2370032E-01 | -2.1711595E-01 | 2.4576825E-01 | -1.8171482E-01 |
| 10 | 99 | -2.094665E-02 | -3.0128721E-02 | 3.7825002E-02 | -2.4120589E-02 | 1.0343827E-02 | -3.8112429E-03 | 1.326982E-03 |
| 12 | -22.088 | 1.5609191E-02 | -2.9708183E-02 | 3.4556389E-02 | -2.46821E-02 | 1.188095E-02 | -3.9379572E-03 | 8.8317659E-04 |
| 13 | 2.34374 | -1.5421359E-02 | 3.5687464E-04 | 1.444194E-03 | -2.0964696E-03 | 1.6311668E-03 | -6.6585504E-04 | 1.5006859E-04 |
| 14 | 11.7035 | -4.6193414E-02 | 2.1279104E-02 | -2.5021382E-02 | 2.401851E-02 | -1.6943856E-02 | 8.5965298E-03 | -3.0112376E-03 |
| 15 | 2.75926 | -5.1727531E-02 | 2.9221099E-02 | -2.3787791E-02 | 1.6870045E-02 | -9.1101296E-03 | 3.6509725E-03 | -1.0457365E-03 |
| 16 | -0.326015 | -2.8349102E-02 | 1.2174763E-02 | -7.1747901E-03 | 3.5839117E-03 | -1.3694503E-03 | 3.8176193E-04 | -7.6611381E-05 |
| 17 | 1.71942 | -5.3862531E-03 | 1.6752151E-03 | -1.1317149E-03 | 5.20647E-04 | -1.6780584E-04 | 3.7302538E-05 | -5.9397383E-06 |
| 18 | -99 | -7.7881235E-02 | 2.5178695E-02 | -5.901164E-03 | 2.0930137E-04 | 4.6825091E-04 | -2.0080341E-04 | 4.6142211E-05 |
| 19 | -0.687373 | -7.3025684E-02 | 2.5941935E-02 | -7.6331979E-03 | 1.6420114E-03 | -2.5394063E-04 | 2.8047841E-05 | -2.1728418E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 6 | 1.2651927E-05 | 4.5612712E-06 | -6.1388182E-07 | 0 | 0 | 0 |
| 7 | 2.735649E-04 | -6.9200949E-05 | 7.1229001E-06 | 0 | 0 | 0 |
| 9 | 8.4228282E-02 | -2.2130804E-02 | 2.5087468E-03 | 0 | 0 | 0 |
| 10 | -3.3443406E-04 | 3.9395694E-05 | -4.0085267E-07 | 0 | 0 | 0 |
| 12 | -1.2756983E-04 | 1.0690509E-05 | -3.9463785E-07 | 0 | 0 | 0 |
| 13 | -1.8626134E-05 | 1.1510608E-06 | -2.4327181E-08 | 0 | 0 | 0 |
| 14 | 7.0804972E-04 | -1.087552E-04 | 1.038124E-05 | -5.5308964E-07 | 1.2385309E-08 | 0 |
| 15 | 2.0737639E-04 | -2.7593278E-05 | 2.3430802E-06 | -1.1451209E-07 | 2.4467656E-09 | 0 |
| 16 | 1.0995109E-05 | -1.1145716E-06 | 7.7660277E-08 | -3.5251797E-09 | 9.3505052E-11 | -1.0958706E-12 |
| 17 | 7.2223832E-07 | -7.1126159E-08 | 5.6298841E-09 | -3.2471338E-10 | 1.1531121E-11 | -1.8304379E-13 |
| 18 | -6.9036564E-06 | 7.0307101E-07 | -4.8579691E-08 | 2.186404E-09 | -5.7926792E-11 | 6.8597288E-13 |
| 19 | 1.1331873E-07 | -3.5970225E-09 | 4.6594289E-11 | 9.0400536E-13 | -4.1456807E-14 | 4.4275261E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.48 | mm | 0.0918 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 361.98 | mm | 2.9 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13 | mm | 0.104 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.67 | mm | 0.189 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.65 | mm | 0.0772 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
