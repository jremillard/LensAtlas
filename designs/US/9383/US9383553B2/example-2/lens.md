# Miniature camera lens, 7 elements, 6.037 mm

- lens: US9383553B2/example-2
- source: US9383553B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.037
- f_number: 2.29
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 7 elements and 14 aspheric surfaces. The focal length is
6.037 mm.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5693 | 0.79 | 1.6893 / 53.08 | element 1, asphere |
| 2 | 36.114 | 0.102 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -105.6986 | 0.5 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.81581 | 0.288 | air | asphere |
| 6 | 7.04456 | 0.674 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 75.0606 | 0.224 | air | asphere |
| 8 | 98.16887 | 0.5 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 7.37772 | 0.483 | air | asphere |
| 10 | -59.77147 | 1.124 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -3.24728 | 0.15 | air | asphere |
| 12 | 4.55972 | 0.65 | 1.63351 / 23.63 | element 6, asphere |
| 13 | 7.07563 | 0.33 | air | asphere |
| 14 | 13.2591 | 0.555 | 1.54492 / 55.89 | element 7, asphere |
| 15 | 2.07346 | 0.612 | air | asphere |
| 16 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.667 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.6268818 | -1.0313686E-03 | 1.8850472E-02 | -1.6959714E-02 | 2.7373124E-02 | -3.4972674E-02 | 2.1715579E-02 | -6.4650587E-03 |
| 2 | 41.777579 | 2.3478891E-03 | -2.7938943E-02 | 2.7868206E-02 | -4.889156E-02 | 6.6805172E-02 | -5.4897905E-02 | 2.3161561E-02 |
| 4 | -50.999193 | -2.4660296E-04 | -2.706654E-02 | 6.9015878E-03 | -4.9534393E-03 | 5.3486046E-02 | -6.3020997E-02 | 2.9672448E-02 |
| 5 | 8.2503128 | 6.6643018E-03 | -8.2808874E-02 | 1.3419686E-01 | -2.2209125E-01 | 2.6701993E-01 | -1.8296623E-01 | 6.4772061E-02 |
| 6 | -34.685109 | 9.1275119E-04 | -2.9328335E-02 | 3.0132701E-02 | -5.1160746E-02 | 4.282837E-02 | -2.7798293E-02 | 1.2614073E-02 |
| 7 | 28.385898 | -1.3240926E-02 | 4.3014508E-02 | -2.35232E-01 | 4.4718667E-01 | -4.6606386E-01 | 2.6407846E-01 | -7.8128762E-02 |
| 8 | -50.992654 | -1.6204471E-03 | -8.0139768E-02 | -5.5285811E-02 | 1.3360824E-01 | -7.7639855E-02 | 1.7398169E-03 | 9.5815443E-03 |
| 9 | 4.9199669 | -1.9838951E-03 | -6.5165576E-02 | -4.9442736E-02 | 1.0660864E-01 | -7.0582105E-02 | 2.0789982E-02 | -2.8452448E-03 |
| 10 | 43.454767 | -1.4755284E-04 | 6.2478139E-03 | -9.8549438E-03 | -2.5590095E-03 | 4.8991048E-03 | -1.6478233E-03 | -2.0497499E-04 |
| 11 | 0 | -7.8043644E-02 | 6.2606467E-02 | -1.1125546E-02 | -9.1793373E-03 | 6.4372766E-03 | -6.3624382E-04 | -3.1469623E-04 |
| 12 | 0 | -9.625816E-02 | 4.8276967E-02 | -2.2144093E-02 | -4.1619718E-03 | 3.3119934E-03 | -2.5653499E-04 | -6.7470551E-05 |
| 13 | 0.9629975 | -7.1328775E-02 | 5.7603016E-02 | -3.4996691E-02 | 5.3854754E-04 | 3.7858664E-03 | -4.8861665E-04 | -1.145501E-04 |
| 14 | 3.5909177 | -4.6308333E-02 | -7.7893305E-02 | 5.0908432E-02 | -5.3816421E-03 | -2.8444092E-03 | 9.0245719E-04 | -9.1661966E-05 |
| 15 | -6.7538716 | -9.4299162E-03 | -5.8837733E-02 | 3.9262387E-02 | -7.5515414E-03 | -1.0009668E-03 | 5.8774573E-04 | -8.0558007E-05 |

| surface | A10 |
|---|---|
| 1 | 4.1349079E-04 |
| 2 | -4.0767414E-03 |
| 4 | -5.1550744E-03 |
| 5 | -9.3178906E-03 |
| 6 | -3.1239376E-03 |
| 7 | 9.0855815E-03 |
| 8 | -1.6456323E-03 |
| 9 | 3.7588836E-04 |
| 10 | 1.2893921E-04 |
| 11 | 6.0785443E-05 |
| 12 | 1.1917363E-05 |
| 13 | 1.9315606E-05 |
| 14 | 2.6800262E-06 |
| 15 | 3.7715606E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.037 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.444 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
