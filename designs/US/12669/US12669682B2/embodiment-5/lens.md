# Camera lens, 7 elements, 12.45 mm, f/1.93

- lens: US12669682B2/embodiment-5
- source: US12669682B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.45
- f_number: 1.93
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal length
is 12.45 mm at f/1.93, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.482 | air | stop |
| 2 | 3.9729 | 2.135 | 1.545 / 56.1 | element 1, asphere |
| 3 | -17.92 | 0.099 | air | asphere |
| 4 | 9.6922 | 0.54 | 1.566 / 37.4 | element 2, asphere |
| 5 | 2.8201 | 1.012 | air | asphere |
| 6 | 14.62 | 0.74 | 1.562 / 44.6 | element 3, asphere |
| 7 | -159.6789 | 0.005 | 1.485 / 53.2 | element 4, asphere |
| 8 | -159.6789 | 0.619 | 1.669 / 19.5 | element 5, asphere |
| 9 | 89.286 | -0.165 | air | asphere |
| 10 | infinity | 1.068 | air |  |
| 11 | -1.6748 | 0.312 | 1.587 / 28.3 | element 6, asphere |
| 12 | -2.2549 | 0.093 | air | asphere |
| 13 | 3.6268 | 0.746 | 1.639 / 23.5 | element 7, asphere |
| 14 | 5.4136 | 3.586 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 2.034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.146972 | 2.91992445E-04 | -9.22038652E-05 | 1.1855379E-05 | -9.14978737E-07 | 1.0296564E-07 | -7.83326585E-08 | 1.62953684E-08 |
| 3 | -90.9003 | 1.85561661E-04 | 1.26663265E-03 | -4.49570213E-04 | 7.03970584E-05 | -3.16520668E-06 | -6.9175921E-07 | 1.24480471E-07 |
| 4 | 7.07833 | -2.53888619E-02 | 8.18907284E-03 | -1.2532362E-03 | -3.5407111E-04 | 2.94129967E-04 | -1.00619949E-04 | 2.21880814E-05 |
| 5 | -0.136784 | -3.72761589E-02 | 9.37113814E-03 | -2.43176588E-03 | 5.18071809E-04 | -1.85315916E-04 | 7.86541216E-05 | -2.31704526E-05 |
| 6 | -83.1241 | -3.16550545E-03 | -1.8028767E-03 | 6.26810092E-04 | 2.13880617E-04 | -4.24944133E-04 | 2.43487421E-04 | -7.56321922E-05 |
| 7 | 99 | -1.14675799E-02 | 1.68434383E-03 | -4.80259036E-03 | 2.58810854E-03 | -5.61836531E-04 | 1.56902388E-05 | 2.19064026E-06 |
| 8 | 99 | -1.14675799E-02 | 1.68434383E-03 | -4.80259036E-03 | 2.58810854E-03 | -5.61836531E-04 | 1.56902387E-05 | 2.19064026E-06 |
| 9 | 17.6368 | -7.80220058E-03 | -4.09061418E-03 | 4.06293543E-03 | -3.60548552E-03 | 2.12049681E-03 | -7.57140763E-04 | 1.57229595E-04 |
| 11 | -1.0555 | 9.1799312E-02 | -1.12101076E-01 | 1.09883333E-01 | -8.194378E-02 | 4.70109365E-02 | -1.97502671E-02 | 5.86270435E-03 |
| 12 | -1.11898 | 3.07499922E-03 | -6.17809849E-03 | 2.14247609E-02 | -2.52196437E-02 | 1.90145222E-02 | -9.28316799E-03 | 3.00079855E-03 |
| 13 | -0.00948727 | -9.96789607E-02 | 6.5716183E-02 | -4.06697428E-02 | 1.9229591E-02 | -6.61866359E-03 | 1.62890115E-03 | -2.83242842E-04 |
| 14 | 0.629322 | -3.72572512E-02 | 6.72191934E-03 | 8.90152434E-04 | -1.96124042E-03 | 1.08794626E-03 | -3.5892757E-04 | 7.81136873E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | -1.43455386E-09 | 4.57132856E-11 | 0 | 0 | 0 |
| 3 | -8.11010951E-09 | 1.98588143E-10 | 0 | 0 | 0 |
| 4 | -3.40204547E-06 | 3.62234729E-07 | -2.55509306E-08 | 1.07093961E-09 | -2.01356199E-11 |
| 5 | 4.14990327E-06 | -4.36286111E-07 | 2.49250941E-08 | -6.01316492E-10 | 0 |
| 6 | 1.37168822E-05 | -1.42529099E-06 | 7.69732828E-08 | -1.60718438E-09 | 0 |
| 7 | 7.78949729E-06 | -2.93775128E-06 | 4.03522578E-07 | -1.99782122E-08 | 0 |
| 8 | 7.78949729E-06 | -2.93775128E-06 | 4.03522578E-07 | -1.99782122E-08 | 0 |
| 9 | -1.53615462E-05 | -3.31248377E-07 | 2.11976519E-07 | -1.36093612E-08 | 0 |
| 11 | -1.20160835E-03 | 1.65013807E-04 | -1.43719412E-05 | 7.10569085E-07 | -1.50570308E-08 |
| 12 | -6.52866689E-04 | 9.49893696E-05 | -8.8833733E-06 | 4.83363288E-07 | -1.16358591E-08 |
| 13 | 3.41652797E-05 | -2.76356921E-06 | 1.40770024E-07 | -3.98166163E-09 | 4.54986355E-11 |
| 14 | -1.14700016E-05 | 1.12434524E-06 | -7.04698557E-08 | 2.55247076E-09 | -4.06247527E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.45 | mm | 0.0498 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.18 | mm | 0.0494 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.88 | mm | 0.191 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -85.51 | mm | 0.684 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.84 | mm | 0.111 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.8 | mm | 0.118 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
