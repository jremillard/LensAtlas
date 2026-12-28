# Miniature camera lens, 7 elements, 6.3 mm, f/1.95

- lens: US12228703B2/embodiment-3
- source: US12228703B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 1.95
- half_field_deg: 44.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 6.3 mm at f/1.95, with a half field of 44.2 degrees.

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
- Half field: 44.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.661 | air | stop |
| 2 | 2.2502 | 0.763 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.8541 | 0.282 | air | asphere |
| 4 | -203.666 | 0.297 | 1.697 / 16.3 | element 2, asphere |
| 5 | 14.6207 | 0.188 | air | asphere |
| 6 | infinity | 0.06 | air |  |
| 7 | 9.9557 | 0.285 | 1.544 / 56 | element 3, asphere |
| 8 | 8.8982 | 0.084 | air | asphere |
| 9 | infinity | 0.009 | air |  |
| 10 | 12.8381 | 0.464 | 1.566 / 37.4 | element 4, asphere |
| 11 | -269.5418 | 0.511 | air | asphere |
| 12 | 15.0844 | 0.31 | 1.614 / 25.6 | element 5, asphere |
| 13 | 14.3788 | 0.596 | air | asphere |
| 14 | 3.2808 | 0.539 | 1.562 / 44.6 | element 6, asphere |
| 15 | 5.1405 | 1.538 | air | asphere |
| 16 | -2.0283 | 0.506 | 1.562 / 44.6 | element 7, asphere |
| 17 | -11.8846 | 0.347 | air | asphere |
| 18 | infinity | 0.21 | 1.755 / 27.5 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.05122 | 3.235588829E-02 | 4.228568188E-02 | -1.071685243E-01 | 1.459558675E-01 | -1.23302175E-01 | 6.593033334E-02 | -2.168951568E-02 |
| 3 | -0.252566 | -3.789544471E-03 | -4.471451514E-03 | 8.859949633E-03 | -1.683717431E-02 | 1.884727381E-02 | -1.264898383E-02 | 4.990648477E-03 |
| 4 | 0 | -4.415127282E-03 | -2.550301768E-02 | 1.015945698E-01 | -1.974009894E-01 | 2.437584744E-01 | -1.92166771E-01 | 9.628856362E-02 |
| 5 | 24.3409 | 1.050838395E-02 | -5.026560529E-02 | 1.51669416E-01 | -2.413592551E-01 | 2.457328219E-01 | -1.563750999E-01 | 5.997952998E-02 |
| 7 | 0 | 3.445734944E-02 | -1.850458728E-01 | 4.808649752E-01 | -8.290146558E-01 | 9.145606277E-01 | -6.421064993E-01 | 2.756867754E-01 |
| 8 | -99 | 1.190604227E-02 | -5.401380758E-02 | 1.038968249E-01 | -1.595572531E-01 | 1.561984599E-01 | -9.167902394E-02 | 3.123715466E-02 |
| 10 | 0 | -3.77382631E-02 | -4.438133999E-02 | 1.433964109E-01 | -2.381498254E-01 | 2.283409319E-01 | -1.246557404E-01 | 3.846864719E-02 |
| 11 | 0 | -3.404421069E-02 | -2.044759862E-02 | 4.859702276E-02 | -7.132716189E-02 | 6.151862681E-02 | -3.111996254E-02 | 9.151570752E-03 |
| 12 | 0 | -3.811760866E-02 | -2.659463449E-02 | 1.35910637E-01 | -2.738435468E-01 | 3.322665111E-01 | -2.701033071E-01 | 1.510826758E-01 |
| 13 | 3.35825 | -7.359030382E-02 | 5.140381426E-02 | -4.027984594E-02 | 2.915396687E-02 | -1.854195483E-02 | 8.628105933E-03 | -2.670786878E-03 |
| 14 | -27.177 | 1.475070646E-02 | -4.839990779E-02 | 2.918469694E-02 | -1.111098225E-02 | 2.735025521E-03 | -4.317137374E-04 | 4.33206218E-05 |
| 15 | -0.388697 | -2.631092918E-02 | -1.018270341E-02 | 7.15848242E-03 | -2.680594808E-03 | 6.986509523E-04 | -1.261975612E-04 | 1.578702942E-05 |
| 16 | -1.02687 | 1.041465171E-02 | -4.57558777E-03 | -9.157348417E-05 | 6.566735824E-04 | -2.049638324E-04 | 3.08976273E-05 | -2.337254959E-06 |
| 17 | 1.50052 | -1.479923477E-02 | 4.764383101E-03 | -7.793116559E-04 | -2.47686577E-04 | 1.766179773E-04 | -4.72828511E-05 | 7.454480556E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 4.005452223E-03 | -3.186387341E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.057102531E-03 | 9.103585627E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | -2.959866497E-02 | 5.079514767E-03 | -3.72074249E-04 | 0 | 0 | 0 | 0 |
| 5 | -1.25782882E-02 | 1.102833314E-03 | 0 | 0 | 0 | 0 | 0 |
| 7 | -6.585824934E-02 | 6.699130574E-03 | 0 | 0 | 0 | 0 | 0 |
| 8 | -5.745265558E-03 | 4.417635913E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | -6.247710058E-03 | 4.133817038E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.42777612E-03 | 9.015412652E-05 | 0 | 0 | 0 | 0 | 0 |
| 12 | -5.81433484E-02 | 1.510160359E-02 | -2.525579155E-03 | 2.451234285E-04 | -1.046721491E-05 | 0 | 0 |
| 13 | 5.376163351E-04 | -6.921562799E-05 | 5.45970585E-06 | -2.377691704E-07 | 4.300476222E-09 | 0 | 0 |
| 14 | -2.636825154E-06 | 8.134186037E-08 | -4.88055306E-11 | -7.127208711E-11 | 1.455606792E-12 | 0 | 0 |
| 15 | -1.369872447E-06 | 8.13596329E-08 | -3.168431443E-09 | 7.304788664E-11 | -7.557258448E-13 | 0 | 0 |
| 16 | 1.522454086E-08 | 1.502865112E-08 | -1.596092428E-09 | 8.593987595E-11 | -2.693363802E-12 | 4.67596299E-14 | -3.490566303E-16 |
| 17 | -7.686505097E-07 | 5.3847634E-08 | -2.583300996E-09 | 8.356091849E-11 | -1.741585874E-12 | 2.110916899E-14 | -1.129983707E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.56 | mm | 0.156 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -170.14 | mm | 1.36 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.66 | mm | 0.173 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -600.94 | mm | 4.81 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.62 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
