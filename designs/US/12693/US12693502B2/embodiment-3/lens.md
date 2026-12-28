# Miniature camera lens, 8 elements, 5.45 mm, f/2.23

- lens: US12693502B2/embodiment-3
- source: US12693502B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 2.23
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing system lens
assembly, imaging apparatus and electronic device". It has 8 elements and 12 aspheric surfaces. The
focal length is 5.45 mm at f/2.23, with a half field of 44.7 degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8948 | 0.8 | 1.665 / 54.7 | element 1 |
| 2 | 4.2199 | 3.082 | air |  |
| 3 | 8.9397 | 1.662 | 1.72 / 50.4 | element 2 |
| 4 | -26.5653 | 0.96 | air |  |
| 5 | infinity | -0.24 | air |  |
| 6 | 5.236 | 0.462 | 1.544 / 56 | element 3, asphere |
| 7 | 6.5838 | 0.526 | air | asphere |
| 8 | infinity | 0.186 | air | stop |
| 9 | 113.3765 | 0.2 | 1.614 / 25.6 | element 4, asphere |
| 10 | 4.4346 | 0.255 | air | asphere |
| 11 | infinity | -0.218 | air |  |
| 12 | 4.4583 | 1.036 | 1.544 / 56 | element 5, asphere |
| 13 | -5.9061 | 0.703 | air | asphere |
| 14 | -19.2308 | 0.558 | 1.587 / 28.3 | element 6, asphere |
| 15 | 429.9565 | 0.606 | air | asphere |
| 16 | 5.9522 | 1.234 | 1.544 / 56 | element 7, asphere |
| 17 | -24.5689 | 1.414 | air | asphere |
| 18 | 9.5152 | 0.641 | 1.587 / 28.3 | element 8, asphere |
| 19 | 2.3808 | 0.45 | air | asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 |  |
| 21 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.9512889E-03 | -9.2392284E-04 | 2.7388863E-04 | 1.2740681E-05 | -1.5394164E-06 | 0 | 0 |
| 7 | 0 | -1.1552963E-02 | -1.8064476E-03 | 8.0791628E-04 | -6.7050518E-05 | 0 | 0 | 0 |
| 9 | 0 | -3.7569587E-02 | 3.3407025E-02 | -4.149016E-02 | 2.941969E-02 | -1.0963327E-02 | 1.3251688E-03 | 3.3597213E-04 |
| 10 | 3.35884 | -7.7698808E-02 | 1.0118293E-01 | -1.1840109E-01 | 8.759225E-02 | -4.0639276E-02 | 1.1351005E-02 | -1.7355675E-03 |
| 12 | -20.7272 | -2.0195594E-02 | 6.1220453E-02 | -7.2245315E-02 | 5.1543056E-02 | -2.284334E-02 | 6.1430434E-03 | -9.1883007E-04 |
| 13 | -1 | -1.6110673E-02 | 2.7463106E-03 | -1.0887513E-04 | -3.4129875E-04 | 2.0993522E-04 | -4.2897222E-05 | 2.0136697E-06 |
| 14 | 0 | -4.0051596E-02 | 1.1865053E-02 | -6.819065E-03 | 3.9727489E-03 | -1.5728842E-03 | 3.6544119E-04 | -4.4319138E-05 |
| 15 | 0 | -4.3182937E-02 | 1.1683353E-02 | -4.0019737E-03 | 1.2766292E-03 | -2.263489E-04 | -5.9305878E-07 | 7.9500017E-06 |
| 16 | 0 | -1.7376368E-02 | 3.8129456E-03 | -2.5856912E-03 | 1.2866582E-03 | -4.3232101E-04 | 9.6345736E-05 | -1.4126272E-05 |
| 17 | 0 | -1.3406676E-03 | -2.4252243E-04 | 1.3710136E-04 | -3.5901183E-04 | 1.971743E-04 | -5.7294748E-05 | 1.0200357E-05 |
| 18 | 0 | -7.0480215E-02 | 1.4487039E-02 | -2.0982539E-03 | 1.7096657E-04 | -5.5810061E-05 | 3.0524955E-05 | -8.1548136E-06 |
| 19 | -1 | -7.5445915E-02 | 2.1527187E-02 | -5.110811E-03 | 9.3087217E-04 | -1.2875658E-04 | 1.3415759E-05 | -1.0397957E-06 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 9 | -8.8608658E-05 | 0 | 0 | 0 | 0 |
| 10 | 1.1047513E-04 | 0 | 0 | 0 | 0 |
| 12 | 5.8580528E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 |
| 14 | 2.0896083E-06 | 0 | 0 | 0 | 0 |
| 15 | -1.218077E-06 | 5.7443397E-08 | 0 | 0 | 0 |
| 16 | 1.3036975E-06 | -6.9418836E-08 | 1.8169557E-09 | -1.584689E-11 | 0 |
| 17 | -1.1525145E-06 | 8.0675202E-08 | -3.1856661E-09 | 5.4224974E-11 | 0 |
| 18 | 1.2210308E-06 | -1.099497E-07 | 5.9406963E-09 | -1.7813687E-10 | 2.2868606E-12 |
| 19 | 5.8712882E-08 | -2.3339889E-09 | 6.1626041E-11 | -9.6693866E-13 | 6.8074132E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.97 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.48 | mm | 0.0758 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.95 | mm | 0.336 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.52 | mm | 0.0602 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -31.33 | mm | 0.251 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.93 | mm | 0.0714 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
