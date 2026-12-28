# Camera lens, 6 elements, 11.84 mm, f/1.92

- lens: US12669682B2/embodiment-3
- source: US12669682B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.84
- f_number: 1.92
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.84 mm at f/1.92, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.501 | air | stop |
| 2 | 3.7346 | 2.037 | 1.545 / 56.1 | element 1, asphere |
| 3 | 47.098 | 0.035 | air | asphere |
| 4 | 5.4174 | 0.42 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.6404 | 0.628 | air | asphere |
| 6 | 6.2266 | 0.658 | 1.544 / 56 | element 3, asphere |
| 7 | 8.2727 | 0.302 | air | asphere |
| 8 | infinity | 0.329 | air |  |
| 9 | 12.8469 | 0.624 | 1.669 / 19.5 | element 4, asphere |
| 10 | 25.9033 | -0.337 | air | asphere |
| 11 | infinity | 1.359 | air |  |
| 12 | -1.4486 | 0.44 | 1.587 / 28.3 | element 5, asphere |
| 13 | -1.8647 | 0.035 | air | asphere |
| 14 | 3.6344 | 0.84 | 1.544 / 56 | element 6, asphere |
| 15 | 5.3213 | 4.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.285707 | 5.83758047E-04 | 5.49905667E-05 | -4.53178746E-05 | 2.72079266E-05 | -9.35660708E-06 | 1.99363143E-06 | -2.67543534E-07 |
| 3 | 0 | 1.39618618E-03 | 2.43261225E-03 | -3.67534963E-03 | 2.70887722E-03 | -1.27149699E-03 | 4.05270239E-04 | -8.98963108E-05 |
| 4 | 0 | -2.06314149E-02 | 8.27249581E-03 | -6.5677944E-03 | 4.69714334E-03 | -2.37633708E-03 | 8.41827485E-04 | -2.10414225E-04 |
| 5 | 0 | -2.96482708E-02 | 6.28792344E-03 | -3.82176043E-03 | 2.75662931E-03 | -1.68477885E-03 | 7.43294695E-04 | -2.27413668E-04 |
| 6 | 0 | -7.1817431E-03 | 1.66082696E-03 | -3.09451713E-03 | 2.89884936E-03 | -1.87954914E-03 | 8.28900879E-04 | -2.45000262E-04 |
| 7 | -10.7015 | -1.05147493E-02 | 2.66541685E-03 | -2.48899447E-03 | 1.87378363E-03 | -1.08709419E-03 | 4.33518304E-04 | -1.12499248E-04 |
| 9 | 0 | -2.00952132E-02 | 2.42541887E-03 | -1.32766057E-03 | 8.64508192E-04 | -4.62508826E-04 | 1.48491067E-04 | -2.81417925E-05 |
| 10 | 0 | -1.92756245E-02 | 1.85246584E-04 | 1.82689178E-03 | -2.38096407E-03 | 1.78075185E-03 | -8.85280548E-04 | 2.90574272E-04 |
| 12 | -1 | 9.08050026E-02 | -9.7568407E-02 | 9.00761032E-02 | -6.44455034E-02 | 3.44786986E-02 | -1.33201826E-02 | 3.60029281E-03 |
| 13 | -1 | 3.2126936E-02 | -2.63389375E-02 | 2.45528214E-02 | -1.71083409E-02 | 8.94899664E-03 | -3.41085435E-03 | 9.32941407E-04 |
| 14 | 0 | -7.05120915E-02 | 3.47532504E-02 | -1.83586109E-02 | 7.6926161E-03 | -2.43443845E-03 | 5.6808112E-04 | -9.61572778E-05 |
| 15 | 0 | -3.87707486E-02 | 1.26667456E-02 | -5.14816654E-03 | 1.73747831E-03 | -4.45099079E-04 | 8.28868294E-05 | -1.0936991E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 2.19318817E-08 | -1.00935672E-09 | 1.97703368E-11 | 0 | 0 |
| 3 | 1.38864324E-05 | -1.46411625E-06 | 1.00411534E-07 | -4.03598267E-09 | 7.21252703E-11 |
| 4 | 3.68834723E-05 | -4.42871867E-06 | 3.46485525E-07 | -1.58965607E-08 | 3.24181172E-10 |
| 5 | 4.66342981E-05 | -6.09707321E-06 | 4.58757657E-07 | -1.51067032E-08 | 0 |
| 6 | 4.78358193E-05 | -5.92303583E-06 | 4.21500621E-07 | -1.31080826E-08 | 0 |
| 7 | 1.8178478E-05 | -1.66573268E-06 | 6.63270843E-08 | 0 | 0 |
| 9 | 2.84915101E-06 | -1.14928967E-07 | 0 | 0 | 0 |
| 10 | -6.22424472E-05 | 8.3982801E-06 | -6.48814094E-07 | 2.18653183E-08 | 0 |
| 12 | -6.52115856E-04 | 7.2894097E-05 | -4.03677439E-06 | 3.55317611E-09 | 7.40999005E-09 |
| 13 | -1.80094783E-04 | 2.38542943E-05 | -2.05892482E-06 | 1.04221016E-07 | -2.34642744E-09 |
| 14 | 1.15791798E-05 | -9.61361952E-07 | 5.20381742E-08 | -1.64389086E-09 | 2.28461502E-11 |
| 15 | 9.94560358E-07 | -5.96839863E-08 | 2.18733367E-09 | -4.18784815E-11 | 2.7992784E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.84 | mm | 0.0474 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.32 | mm | 0.0586 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.56 | mm | 0.332 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 37.38 | mm | 0.299 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.16 | mm | 0.145 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.93 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
