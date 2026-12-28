# Miniature camera lens, 6 elements, 3.61 mm, f/2.4

- lens: US12717117B2/embodiment-3
- source: US12717117B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.4
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.61 mm at f/2.4, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3333 | 0.2 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.8795 | 0.694 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -9.0909 | 0.636 | 1.544 / 56 | element 2, asphere |
| 5 | -1.8342 | 0.1 | air | asphere |
| 6 | infinity | 4.2 | 1.933 / 18.8 |  |
| 7 | infinity | 0.5 | air |  |
| 8 | 7.6336 | 0.23 | 1.686 / 18.4 | element 3, asphere |
| 9 | 2.6073 | 0.062 | air | asphere |
| 10 | 3.5414 | 1.82 | 1.544 / 56 | element 4, asphere |
| 11 | -4.1417 | 0.1 | air | asphere |
| 12 | infinity | 0.992 | air |  |
| 13 | -7.4074 | 1.172 | 1.544 / 56 | element 5, asphere |
| 14 | -1.8076 | 0.208 | air | asphere |
| 15 | 1.6351 | 0.477 | 1.686 / 18.4 | element 6, asphere |
| 16 | 0.9654 | 0.957 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.4662 | 9.9010126E-02 | -1.8264831E-01 | 1.5815657E-01 | -1.335755E-01 | 8.2886832E-02 | -3.0324354E-02 | 4.7758492E-03 |
| 2 | -2.31687 | 2.0802549E-01 | -1.3218043E-01 | -5.2990846E-02 | 3.7965958E-01 | -6.1248411E-01 | 4.6530871E-01 | -1.3320007E-01 |
| 4 | -88.8129 | 7.5042457E-03 | 2.3109616E-03 | 1.9238736E-02 | -5.2915641E-02 | 6.6517981E-02 | -3.9124476E-02 | 9.8277122E-03 |
| 5 | -0.329186 | -8.0382018E-03 | -6.2260301E-03 | 4.8885025E-03 | -2.9467701E-02 | 4.6829322E-02 | -3.6495265E-02 | 1.1316079E-02 |
| 8 | -80.2658 | -4.6586578E-02 | 8.3946692E-02 | -7.6690073E-02 | 3.8432239E-02 | -8.1285827E-03 | -2.0479434E-03 | 2.0190599E-03 |
| 9 | -7.639 | -4.2988207E-02 | 7.9109498E-02 | -7.3714993E-02 | 4.3131792E-02 | -1.6825955E-02 | 4.4661944E-03 | -8.0363646E-04 |
| 10 | -10.2839 | 2.0835139E-02 | -2.5266381E-02 | 2.0685937E-02 | -1.1347836E-02 | 4.3933658E-03 | -1.1976357E-03 | 2.2151549E-04 |
| 11 | 0.409481 | 3.5841017E-02 | -1.839317E-02 | 2.8628757E-04 | 3.4430311E-03 | -1.660455E-03 | 3.951276E-04 | -5.2974582E-05 |
| 13 | -84.8353 | 6.4731713E-02 | -1.9067262E-02 | -8.8259187E-04 | 2.049422E-03 | -6.1067698E-04 | 9.0921009E-05 | -7.3130405E-06 |
| 14 | -6.97843 | 6.9699567E-03 | 3.3713967E-02 | -3.2402847E-02 | 1.4792643E-02 | -4.1846287E-03 | 7.870495E-04 | -9.9387095E-05 |
| 15 | -1.7454 | -5.296428E-02 | -9.6892009E-03 | 5.3732754E-03 | -1.0635739E-03 | 1.3882579E-04 | -2.1023956E-05 | 3.5784678E-06 |
| 16 | -2.04259 | -8.1309228E-02 | 1.9317342E-02 | -3.09059E-03 | 4.3886179E-04 | -6.712305E-05 | 7.3398081E-06 | -4.2003635E-07 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 8 | -6.6450249E-04 | 1.1876546E-04 | -1.1472089E-05 | 4.7027283E-07 |
| 9 | 9.4523732E-05 | -6.5936747E-06 | 2.0713784E-07 | 0 |
| 10 | -2.6147871E-05 | 1.7642709E-06 | -5.1568763E-08 | 0 |
| 11 | 3.7979191E-06 | -1.1184964E-07 | 0 | 0 |
| 13 | 2.9327355E-07 | -4.3398119E-09 | 0 | 0 |
| 14 | 8.1359568E-06 | -3.8936029E-07 | 8.2125058E-09 | 0 |
| 15 | -3.9120314E-07 | 2.1758031E-08 | -4.7602436E-10 | 0 |
| 16 | 9.4935076E-09 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
