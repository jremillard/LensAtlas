# Miniature camera lens, 7 elements, 8.74 mm, f/1.79

- lens: US12481132B2/embodiment-8
- source: US12481132B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.74
- f_number: 1.79
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 8.74 mm at f/1.79, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.97 | air | stop |
| 2 | 3.3066 | 1.091 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.7904 | 0.24 | air | asphere |
| 4 | 9.2183 | 0.314 | 1.656 / 21.3 | element 2, asphere |
| 5 | 5.1522 | 0.144 | air | asphere |
| 6 | 7.4286 | 0.794 | 1.544 / 56 | element 3, asphere |
| 7 | 202.3349 | 0.152 | air | asphere |
| 8 | infinity | 0.468 | air |  |
| 9 | -96.3586 | 0.38 | 1.705 / 14 | element 4, asphere |
| 10 | 54.0288 | -0.324 | air | asphere |
| 11 | infinity | 0.858 | air |  |
| 12 | -31.1781 | 0.604 | 1.614 / 25.6 | element 5, asphere |
| 13 | -45.9997 | 0.582 | air | asphere |
| 14 | 2.8959 | 0.514 | 1.566 / 37.4 | element 6, asphere |
| 15 | 3.9561 | 1.972 | air | asphere |
| 16 | -7.0672 | 0.899 | 1.534 / 56 | element 7, asphere |
| 17 | 8.6957 | 1.009 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.324995461E-03 | 6.762095433E-03 | -9.030856584E-03 | 7.586166404E-03 | -4.267419655E-03 | 1.64178775E-03 | -4.341340907E-04 |
| 3 | 0 | 2.080905296E-03 | -1.664284383E-03 | 5.496081496E-04 | 4.367906542E-04 | -5.841505352E-04 | 2.979955727E-04 | -7.923553715E-05 |
| 4 | 0 | -1.904131433E-03 | -4.75848914E-03 | 6.11536099E-03 | -5.592380993E-03 | 3.75947382E-03 | -1.753810885E-03 | 5.594310597E-04 |
| 5 | 0 | -1.729360275E-03 | -5.386594426E-03 | 5.491638765E-03 | -4.129692247E-03 | 2.397521185E-03 | -1.009020205E-03 | 2.987637343E-04 |
| 6 | 0 | 6.194870005E-04 | 4.093626317E-04 | -3.531723684E-03 | 5.811005219E-03 | -5.402604235E-03 | 3.245204022E-03 | -1.283225596E-03 |
| 7 | 0 | -5.533054736E-03 | 1.189273331E-02 | -3.382003346E-02 | 5.726294496E-02 | -6.169040286E-02 | 4.437656003E-02 | -2.178818941E-02 |
| 9 | 0 | -1.681505047E-02 | -1.482761443E-02 | 4.125870379E-02 | -6.637043488E-02 | 6.77614577E-02 | -4.637884169E-02 | 2.18640787E-02 |
| 10 | 0 | -2.435342074E-02 | 2.170925665E-02 | -4.235776646E-02 | 5.847535197E-02 | -5.759492698E-02 | 4.046629663E-02 | -2.03083576E-02 |
| 12 | 0 | -3.507663146E-02 | 5.527487363E-02 | -9.075631988E-02 | 1.096970521E-01 | -9.446890922E-02 | 5.765907397E-02 | -2.509907287E-02 |
| 13 | 0 | -5.359879858E-02 | 4.551399015E-02 | -4.455048167E-02 | 3.674729485E-02 | -2.266812096E-02 | 1.006069606E-02 | -3.188684388E-03 |
| 14 | -0.973867 | -4.200516469E-02 | 8.331558112E-03 | -1.787498663E-03 | -1.066983066E-04 | 2.225939485E-04 | -7.901803001E-05 | 1.621372179E-05 |
| 15 | -0.91278 | -1.550525135E-02 | -1.809297761E-03 | 1.304490666E-03 | -5.476530819E-04 | 1.559946654E-04 | -2.937169287E-05 | 3.710863821E-06 |
| 16 | 0 | -2.159215438E-02 | 3.328088089E-03 | 2.221719178E-04 | -2.644860289E-04 | 6.310776959E-05 | -8.166355351E-06 | 6.729866399E-07 |
| 17 | 0 | -2.608507857E-02 | 5.770305762E-03 | -1.252806245E-03 | 2.438264127E-04 | -3.906261269E-05 | 4.695541117E-06 | -4.079290347E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 7.789736111E-05 | -9.152834965E-06 | 6.534769037E-07 | -2.40610501E-08 | 2.822102602E-10 | 0 | 0 |
| 3 | 1.035336377E-05 | -2.464390433E-07 | -8.457994717E-08 | 6.60008402E-09 | 0 | 0 | 0 |
| 4 | -1.191777829E-04 | 1.616094945E-05 | -1.258079486E-06 | 4.264602285E-08 | 0 | 0 | 0 |
| 5 | -5.729147246E-05 | 6.213294268E-06 | -2.856418699E-07 | 0 | 0 | 0 | 0 |
| 6 | 3.348874845E-04 | -5.56134757E-05 | 5.311133779E-06 | -2.213529056E-07 | 0 | 0 | 0 |
| 7 | 7.326452177E-03 | -1.659081736E-03 | 2.417288982E-04 | -2.045368555E-05 | 7.633122603E-07 | 0 | 0 |
| 9 | -7.132403824E-03 | 1.58317923E-03 | -2.283040892E-04 | 1.928403412E-05 | -7.237031E-07 | 0 | 0 |
| 10 | 7.267522537E-03 | -1.835289092E-03 | 3.189293825E-04 | -3.623867961E-05 | 2.420718083E-06 | -7.198111842E-08 | 0 |
| 12 | 7.803891713E-03 | -1.718105801E-03 | 2.613870689E-04 | -2.611764344E-05 | 1.540817452E-06 | -4.062435917E-08 | 0 |
| 13 | 7.184170804E-04 | -1.137230023E-04 | 1.232484711E-05 | -8.685642716E-07 | 3.578428376E-08 | -6.529561296E-10 | 0 |
| 14 | -2.21541826E-06 | 2.075403266E-07 | -1.312263961E-08 | 5.328114355E-10 | -1.249642337E-11 | 1.283997527E-13 | 0 |
| 15 | -3.189761466E-07 | 1.86425087E-08 | -7.235637276E-10 | 1.746851456E-11 | -2.191827497E-13 | 4.657278596E-16 | 1.277987237E-17 |
| 16 | -3.758139844E-08 | 1.455599474E-09 | -3.903055775E-11 | 7.056178742E-13 | -8.088368253E-15 | 5.157593531E-17 | -1.304976824E-19 |
| 17 | 2.542454662E-08 | -1.13371379E-09 | 3.580915996E-11 | -7.815499886E-13 | 1.120192731E-14 | -9.481899091E-17 | 3.590496097E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.74 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.71 | mm | 0.0777 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.37 | mm | 0.147 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.15 | mm | 0.113 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -49.07 | mm | 0.393 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -160.03 | mm | 1.28 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.24 | mm | 0.13 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
