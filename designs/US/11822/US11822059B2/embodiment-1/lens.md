# Miniature camera lens, 9 elements, 5.51 mm, f/1.9

- lens: US11822059B2/embodiment-1
- source: US11822059B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 1.9
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.51 mm at f/1.9, with a half
field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.385 | air | stop in the patent, stop |
| 2 | 2.686 | 0.338 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.349 | 0.225 | air | 2 in the patent, asphere |
| 4 | 3.09 | 0.674 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -13.993 | 0.1 | air | 4 in the patent, asphere |
| 6 | 8.13 | 0.2 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.912 | 0.578 | air | 6 in the patent, asphere |
| 8 | 65.561 | 0.246 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 447.993 | 0.1 | air | 8 in the patent, asphere |
| 10 | -18.264 | 0.305 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -19.539 | 0.1 | air | 10 in the patent, asphere |
| 12 | -18.501 | 0.4 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -12.638 | 0.206 | air | 12 in the patent, asphere |
| 14 | 4.119 | 0.341 | 1.5872 / 28.3 | 13 in the patent, element 7, asphere |
| 15 | 3.202 | 0.258 | air | 14 in the patent, asphere |
| 16 | 2.677 | 0.623 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 24.664 | 0.832 | air | 16 in the patent, asphere |
| 18 | -10.81 | 0.403 | 1.5346 / 55.69 | 17 in the patent, element 9, asphere |
| 19 | 2.881 | 0.221 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.563 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11388 | -8.2269E-03 | 3.1895E-02 | -9.036E-02 | 1.5115E-01 | -1.5839E-01 | 1.0415E-01 | -4.1706E-02 |
| 3 | 0.11895 | 3.2171E-03 | -3.043E-03 | 1.0735E-02 | -1.5188E-02 | 1.1216E-02 | -4.0934E-03 | 5.5538E-04 |
| 4 | 1.6793 | -3.9328E-03 | 6.0052E-03 | -1.4498E-02 | 1.3911E-02 | -7.5877E-03 | 2.3003E-03 | -3.0315E-04 |
| 5 | -99 | 9.5938E-03 | -2.0841E-02 | 2.0442E-02 | -1.574E-02 | 7.9424E-03 | -2.0412E-03 | 1.9608E-04 |
| 6 | -0.85315 | -2.457E-02 | 1.6634E-02 | -5.6758E-03 | 2.7666E-03 | -1.0689E-03 | 2.3239E-04 | -2.6976E-05 |
| 7 | -0.7271 | -3.2995E-02 | 2.5052E-02 | -3.6251E-03 | -3.057E-03 | 2.8826E-03 | -9.7638E-04 | 1.2099E-04 |
| 8 | 99 | 1.8708E-03 | -1.4349E-01 | 3.1323E-01 | -4.815E-01 | 4.7918E-01 | -3.0598E-01 | 1.2134E-01 |
| 9 | -99 | 5.9327E-02 | -2.5593E-01 | 4.1252E-01 | -4.6142E-01 | 3.4686E-01 | -1.7175E-01 | 5.3693E-02 |
| 10 | 98.196 | 1.0661E-01 | -2.9973E-01 | 4.1946E-01 | -3.6771E-01 | 2.1491E-01 | -8.5263E-02 | 2.2177E-02 |
| 11 | 53.165 | 7.7539E-02 | -2.2315E-01 | 2.4849E-01 | -1.4442E-01 | 4.6338E-02 | -7.9233E-03 | 5.7503E-04 |
| 12 | 63.722 | 6.5148E-02 | -1.7177E-01 | 1.7165E-01 | -8.9375E-02 | 2.5594E-02 | -3.7686E-03 | 2.2041E-04 |
| 13 | 36.048 | 1.1315E-02 | -8.9538E-02 | 9.9694E-02 | -7.1187E-02 | 3.6807E-02 | -1.3464E-02 | 3.2333E-03 |
| 14 | -17.632 | -3.3839E-02 | 1.4781E-02 | -5.9833E-03 | -1.2349E-03 | 2.8581E-03 | -1.5435E-03 | 4.0153E-04 |
| 15 | -3.837 | -1.3468E-01 | 1.0833E-01 | -6.7637E-02 | 2.8458E-02 | -7.5292E-03 | 1.0704E-03 | -4.2791E-05 |
| 16 | -5.615 | -4.0206E-02 | 1.4727E-02 | -7.2109E-03 | 6.6264E-04 | 7.1231E-04 | -3.6309E-04 | 7.7141E-05 |
| 17 | 50.38 | 3.6789E-02 | -2.8316E-02 | 9.8467E-03 | -2.6143E-03 | 5.0498E-04 | -6.2831E-05 | 4.6208E-06 |
| 18 | -2.0814 | -7.2372E-02 | 1.2909E-02 | 2.4735E-04 | -2.1209E-04 | 8.5756E-06 | 2.0436E-06 | -2.6824E-07 |
| 19 | -6.3821 | -5.8536E-02 | 1.7513E-02 | -4.4001E-03 | 8.9502E-04 | -1.3033E-04 | 1.2433E-05 | -7.2482E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 9.2715E-03 | -8.7694E-04 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.7254E-02 | 2.6553E-03 |
| 9 | -9.5805E-03 | 7.4414E-04 |
| 10 | -3.3778E-03 | 2.2576E-04 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | -4.4281E-04 | 2.5642E-05 |
| 14 | -5.1311E-05 | 2.5876E-06 |
| 15 | -6.6536E-06 | 6.1622E-07 |
| 16 | -7.7011E-06 | 2.9433E-07 |
| 17 | -1.7857E-07 | 2.6909E-09 |
| 18 | 1.2836E-08 | -2.2863E-10 |
| 19 | 2.3293E-08 | -3.1592E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 4.36 | mm | 0.0872 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 4.26067): the printed height may be that of the image sensor,
  or a rounded field angle.
