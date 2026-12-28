# Miniature camera lens, 7 elements, 5.77 mm, f/1.65

- lens: US12481132B2/embodiment-6
- source: US12481132B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.77
- f_number: 1.65
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 5.77 mm at f/1.65, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.801 | air | stop |
| 2 | 2.2735 | 0.775 | 1.589 / 61.2 | element 1, asphere |
| 3 | 4.4634 | 0.273 | air | asphere |
| 4 | 4.4035 | 0.215 | 1.686 / 18.4 | element 2, asphere |
| 5 | 2.9286 | 0.084 | air | asphere |
| 6 | 5.4551 | 0.572 | 1.544 / 56 | element 3, asphere |
| 7 | -62.8713 | 0.069 | air | asphere |
| 8 | infinity | 0.306 | air |  |
| 9 | -72.7305 | 0.382 | 1.686 / 18.4 | element 4, asphere |
| 10 | 52.1165 | -0.17 | air | asphere |
| 11 | infinity | 0.705 | air |  |
| 12 | -17.4418 | 0.382 | 1.596 / 30.7 | element 5, asphere |
| 13 | -66.4155 | 0.269 | air | asphere |
| 14 | 1.6317 | 0.335 | 1.544 / 56 | element 6, asphere |
| 15 | 2.2299 | 1.272 | air | asphere |
| 16 | -3.7645 | 0.407 | 1.534 / 56 | element 7, asphere |
| 17 | 8.3858 | 0.617 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.579954566E-02 | 8.601091708E-02 | -2.699064219E-01 | 5.426283591E-01 | -7.307723773E-01 | 6.78259792E-01 | -4.395403986E-01 |
| 3 | 0 | -2.385950348E-03 | 2.434785713E-02 | -6.369713349E-02 | 9.947914988E-02 | -7.798074137E-02 | 1.111295149E-02 | 3.316708446E-02 |
| 4 | 0 | -4.79522535E-02 | 2.135686203E-02 | 6.132676249E-03 | -5.458108197E-02 | 1.005288177E-01 | -1.072020189E-01 | 7.41209825E-02 |
| 5 | 0 | -6.46597817E-02 | 8.969129768E-02 | -2.30870533E-01 | 4.539475782E-01 | -5.912689708E-01 | 4.893747865E-01 | -2.514305705E-01 |
| 6 | 0 | -2.111966069E-02 | 1.054000276E-01 | -3.673740404E-01 | 8.416007582E-01 | -1.247182519E+00 | 1.213504618E+00 | -7.84897881E-01 |
| 7 | 0 | -4.749187371E-02 | 3.14492212E-01 | -1.603128131E+00 | 5.047586158E+00 | -1.030929677E+01 | 1.418302824E+01 | -1.338581457E+01 |
| 9 | 0 | -4.94443877E-02 | -6.250212157E-02 | 2.70829108E-01 | -7.014457313E-01 | 1.120389354E+00 | -1.131893839E+00 | 7.082259738E-01 |
| 10 | 58.9686 | -4.626161131E-02 | 7.911447312E-03 | -1.646336607E-02 | -5.923663E-03 | 9.428068399E-02 | -2.138625561E-01 | 2.591183328E-01 |
| 12 | 0 | -4.549126682E-02 | 4.413444481E-02 | -9.79978116E-02 | 3.225653171E-01 | -7.651012873E-01 | 1.129506073E+00 | -1.089654047E+00 |
| 13 | 0.0000188628 | -1.631057617E-01 | 1.677147753E-01 | -1.231111236E-01 | 4.749907149E-02 | 3.82532223E-03 | -1.701214333E-02 | 1.083047003E-02 |
| 14 | -1.03075 | -1.367627512E-01 | 7.422296065E-02 | -5.680111304E-02 | 3.652480008E-02 | -1.835686537E-02 | 6.815924719E-03 | -1.82617845E-03 |
| 15 | -0.900116 | -6.661356956E-03 | -5.353834448E-02 | 4.532090517E-02 | -2.429303031E-02 | 8.940114069E-03 | -2.286726779E-03 | 4.03907521E-04 |
| 16 | 0 | -9.246737698E-02 | 8.88841484E-02 | -6.63804624E-02 | 3.603605988E-02 | -1.345178953E-02 | 3.5148487E-03 | -6.568700747E-04 |
| 17 | 0 | -1.147714976E-01 | 8.627349062E-02 | -5.389312035E-02 | 2.403699986E-02 | -7.61290574E-03 | 1.730581786E-03 | -2.845743428E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 1.984835919E-01 | -6.120328913E-02 | 1.228038848E-02 | -1.444017963E-03 | 7.54175484E-05 | 0 |
| 3 | -3.059236346E-02 | 1.245518191E-02 | -2.53208852E-03 | 2.080631681E-04 | 0 | 0 |
| 4 | -3.353887435E-02 | 9.56822699E-03 | -1.557044627E-03 | 1.096903741E-04 | 0 | 0 |
| 5 | 7.737931329E-02 | -1.303863573E-02 | 9.23089747E-04 | 0 | 0 | 0 |
| 6 | 3.383507515E-01 | -9.458462491E-02 | 1.566516173E-02 | -1.173001111E-03 | 0 | 0 |
| 7 | 8.680102132E+00 | -3.799762715E+00 | 1.072387988E+00 | -1.760677805E-01 | 1.276852121E-02 | 0 |
| 9 | -2.453043658E-01 | 2.33406724E-02 | 1.39911581E-02 | -5.06945993E-03 | 5.166892998E-04 | 0 |
| 10 | -1.92630266E-01 | 9.045591455E-02 | -2.620001436E-02 | 4.276458947E-03 | -3.008477474E-04 | 0 |
| 12 | 7.104861915E-01 | -3.163126522E-01 | 9.489637363E-02 | -1.836071664E-02 | 2.068981895E-03 | -1.031014377E-04 |
| 13 | -3.855506934E-03 | 8.636458544E-04 | -1.20903965E-04 | 9.662002392E-06 | -3.356121915E-07 | 0 |
| 14 | 3.491762584E-04 | -4.693361945E-05 | 4.315599245E-06 | -2.579376848E-07 | 9.021668504E-09 | -1.401216882E-10 |
| 15 | -4.763039727E-05 | 3.390404961E-06 | -9.347787923E-08 | -5.196521879E-09 | 5.068026708E-10 | -1.233671203E-11 |
| 16 | 8.854935365E-05 | -8.545859098E-06 | 5.75201001E-07 | -2.559268549E-08 | 6.751019929E-10 | -7.980350168E-12 |
| 17 | 3.37755493E-05 | -2.852585395E-06 | 1.665036547E-07 | -6.363998087E-09 | 1.430038014E-10 | -1.430313904E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.77 | mm | 0.0231 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.95 | mm | 0.0556 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.55 | mm | 0.108 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.25 | mm | 0.074 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -44.2 | mm | 0.354 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -39.8 | mm | 0.318 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.34 | mm | 0.0747 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
