# Miniature camera lens, 7 elements, 6.17 mm, f/1.85

- lens: US12481132B2/embodiment-4
- source: US12481132B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 1.85
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 6.17 mm at f/1.85, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.725 | air | stop |
| 2 | 2.2166 | 0.741 | 1.589 / 61.2 | element 1, asphere |
| 3 | 4.3547 | 0.228 | air | asphere |
| 4 | 6.8145 | 0.23 | 1.686 / 18.4 | element 2, asphere |
| 5 | 3.9012 | 0.109 | air | asphere |
| 6 | 5.1813 | 0.526 | 1.544 / 56 | element 3, asphere |
| 7 | 35.712 | 0.051 | air | asphere |
| 8 | infinity | 0.268 | air |  |
| 9 | 21.9051 | 0.282 | 1.686 / 18.4 | element 4, asphere |
| 10 | 14.8244 | 0.53 | air | asphere |
| 11 | -104.1987 | 0.316 | 1.599 / 30.2 | element 5, asphere |
| 12 | -29.0033 | 0.526 | air | asphere |
| 13 | 2.5156 | 0.364 | 1.544 / 56 | element 6, asphere |
| 14 | 3.3582 | 1.308 | air | asphere |
| 15 | -1.9204 | 0.686 | 1.534 / 56 | element 7, asphere |
| 16 | -6.9702 | 0.478 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.302629331E-02 | 7.035593843E-02 | -2.210991943E-01 | 4.368177742E-01 | -5.761894095E-01 | 5.253879535E-01 | -3.36855367E-01 |
| 3 | 0 | -4.133746354E-03 | 3.736444506E-02 | -1.572527353E-01 | 3.968285962E-01 | -6.21043971E-01 | 6.242350804E-01 | -4.088296646E-01 |
| 4 | 0 | -2.671874392E-02 | 3.811742147E-02 | -5.42596837E-02 | 6.096832126E-02 | -4.614895573E-02 | 1.723548751E-02 | 6.795745718E-03 |
| 5 | 0 | -2.965680249E-02 | 2.331241626E-02 | 2.155136707E-02 | -9.630454636E-02 | 1.4142104E-01 | -1.198429866E-01 | 6.836574749E-02 |
| 6 | 0 | -1.092341877E-02 | -2.706021806E-02 | 1.806377932E-01 | -4.801470129E-01 | 7.643408028E-01 | -7.852066003E-01 | 5.318539924E-01 |
| 7 | 0 | -3.653194006E-02 | 1.667822954E-01 | -9.454472925E-01 | 3.392905909E+00 | -7.869477346E+00 | 1.219627495E+01 | -1.286540915E+01 |
| 9 | 0 | -5.516646577E-02 | -8.701484236E-02 | 2.330936677E-01 | -1.211070966E-01 | -8.52340545E-01 | 2.524301942E+00 | -3.550720703E+00 |
| 10 | 0 | -5.953782187E-02 | 1.430160668E-02 | -7.482932676E-02 | 2.003067316E-01 | -2.845019894E-01 | 1.903768654E-01 | 9.430282744E-03 |
| 11 | 0 | -8.86198356E-02 | 2.099309056E-01 | -6.834182923E-01 | 1.525144401E+00 | -2.374264761E+00 | 2.613648664E+00 | -2.067930328E+00 |
| 12 | 0 | -1.080264806E-01 | 1.222194538E-01 | -1.97008723E-01 | 2.555483471E-01 | -2.469756744E-01 | 1.718006511E-01 | -8.521208356E-02 |
| 13 | -1 | -6.470318075E-02 | -8.760141473E-03 | 9.937185354E-03 | -1.582184388E-02 | 1.690602426E-02 | -1.079172599E-02 | 4.386863127E-03 |
| 14 | 0 | -1.488574503E-02 | -3.717539761E-02 | 2.149794449E-02 | -1.059211311E-02 | 5.309872366E-03 | -2.250324126E-03 | 6.9392412E-04 |
| 15 | -1 | 2.124017685E-02 | -1.671696853E-02 | 1.296492776E-02 | -7.847173609E-03 | 3.020305432E-03 | -7.288690265E-04 | 1.152486936E-04 |
| 16 | 0 | 2.047629334E-03 | -7.315294375E-03 | 4.437929074E-03 | -1.866632566E-03 | 5.229663242E-04 | -9.775623601E-05 | 1.247611062E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 1.518960269E-01 | -4.726497258E-02 | 9.677990924E-03 | -1.174597439E-03 | 6.400918506E-05 | 0 |
| 3 | 1.731102831E-01 | -4.54657764E-02 | 6.68840074E-03 | -4.180072574E-04 | 0 | 0 |
| 4 | -1.188166732E-02 | 6.108497726E-03 | -1.482800868E-03 | 1.435182734E-04 | 0 | 0 |
| 5 | -2.602609733E-02 | 5.779969034E-03 | -5.493618328E-04 | 0 | 0 | 0 |
| 6 | -2.317139024E-01 | 6.088831571E-02 | -8.426974009E-03 | 4.304926752E-04 | 0 | 0 |
| 7 | 9.260737917E+00 | -4.473430592E+00 | 1.385959992E+00 | -2.486676635E-01 | 1.962811861E-02 | 0 |
| 9 | 3.010299189E+00 | -1.610739407E+00 | 5.330890474E-01 | -9.973823704E-02 | 8.066807019E-03 | 0 |
| 10 | -1.187109968E-01 | 9.501671596E-02 | -3.703571121E-02 | 7.43870166E-03 | -6.150170524E-04 | 0 |
| 11 | 1.182366912E+00 | -4.852149501E-01 | 1.396378727E-01 | -2.679627126E-02 | 3.080895963E-03 | -1.603928827E-04 |
| 12 | 2.960517622E-02 | -6.959888877E-03 | 1.045730839E-03 | -9.016465918E-05 | 3.384189548E-06 | 0 |
| 13 | -1.182339657E-03 | 2.14201408E-04 | -2.579515157E-05 | 1.979050895E-06 | -8.749005164E-08 | 1.695297957E-09 |
| 14 | -1.476680043E-04 | 2.132069826E-05 | -2.048650864E-06 | 1.254107403E-07 | -4.425388436E-09 | 6.849895435E-11 |
| 15 | -1.231920875E-05 | 8.986479412E-07 | -4.411267081E-08 | 1.392544267E-09 | -2.547288425E-11 | 2.043375577E-13 |
| 16 | -1.102668661E-06 | 6.716498912E-08 | -2.731618928E-09 | 6.884279298E-11 | -9.102475624E-13 | 3.902327519E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.74 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.07 | mm | 0.0886 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -67.95 | mm | 0.544 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 67.03 | mm | 0.536 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.99 | mm | 0.128 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
