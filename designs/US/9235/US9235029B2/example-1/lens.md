# Miniature camera lens, 5 elements, 4.367 mm

- lens: US9235029B2/example-1
- source: US9235029B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.367
- f_number: 2.64
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.367
mm.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.182 | air | stop |
| 2 | 1.58994 | 0.412 | 1.5339 / 55.95 | element 1, asphere |
| 3 | 10.91677 | 0.1 | air | asphere |
| 4 | -7.55071 | 0.349 | 1.6332 / 22 | element 2, asphere |
| 5 | -20.94753 | 0.6 | air | asphere |
| 6 | -4.16394 | 0.493 | 1.5338 / 55.8 | element 3, asphere |
| 7 | -4.1836 | 0.506 | air | asphere |
| 8 | 20.94741 | 0.441 | 1.6337 / 23.7 | element 4, asphere |
| 9 | -20.94753 | 0.1 | air | asphere |
| 10 | 9.56013 | 1.017 | 1.5338 / 55.8 | element 5, asphere |
| 11 | 2.07517 | 0.487 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.197553 | -2.9510637E-02 | 9.661157E-01 | -1.573092E+00 | 1.1943657E+00 | -1.7893743E+00 | 6.8236503E+00 | -1.0866183E+01 |
| 3 | -24.479016 | -3.0225634E-02 | 2.0961256E-01 | -1.2891727E+00 | 2.5969819E+00 | -1.3282881E+00 | -2.7816247E+00 | 3.6666605E+00 |
| 4 | -17.806296 | -3.9039137E-02 | 1.921354E-01 | -1.3508412E+00 | 8.0616469E+00 | -3.9675754E+01 | 1.2593862E+02 | -2.3505639E+02 |
| 5 | 0.00000899999999993 | 4.3782479E-02 | -3.816437E-02 | -1.7068379E+00 | 1.1503519E+01 | -3.2342947E+01 | 4.1416439E+01 | -1.5381973E+00 |
| 6 | -25.852523 | -1.2182741E-02 | -4.642568E-03 | -5.5318142E-01 | -2.7144082E-01 | 4.7866473E+00 | -7.9996572E+00 | -8.2976059E-01 |
| 7 | -10.8533211 | 1.8157541E-02 | -3.2361114E-01 | 3.7057001E-01 | -2.3488763E-01 | -4.5179747E-01 | 5.406954E-01 | 5.7289226E-01 |
| 8 | -0.00069154 | 1.3756403E-01 | -6.7018041E-01 | 2.4025932E+00 | -5.9726073E+00 | 1.0038132E+01 | -1.3063663E+01 | 1.3778315E+01 |
| 9 | 0.7198259 | 2.3336216E-01 | 4.429228E-02 | -4.3842794E-01 | 3.1625362E-01 | -4.7434984E-01 | 7.7608183E-01 | -5.282094E-01 |
| 10 | -7.2360277 | 3.3852163E-01 | -3.1788433E-01 | -3.0644189E-01 | 3.1012273E-01 | 3.8099209E-02 | -8.5542504E-02 | -1.2920455E-02 |
| 11 | -5.4784535 | 1.4057931E-01 | -4.3922311E-01 | 6.9456892E-01 | -8.6625712E-01 | 6.918654E-01 | -3.1208015E-01 | 6.9672117E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -6.8436225E+00 | 4.7030947E+01 | -4.9548162E+01 | -2.2531192E+01 | 7.7139454E+01 | -3.0912496E+01 | -3.8820784E+01 |
| 3 | 5.0524651E+00 | -3.7898934E+01 | 8.7522021E+01 | -6.6543414E+01 | -3.9322545E+01 | 6.0173274E+01 | 3.2259029E+01 |
| 4 | 2.2945706E+02 | -5.2572069E+01 | -8.4509909E+01 | -2.6080272E+01 | 2.4956388E+02 | -3.2385285E+02 | 2.1680301E+02 |
| 5 | -5.2528365E+01 | 1.1835389E+01 | 1.1237551E+02 | -1.3474351E+02 | -6.0459613E+00 | 1.2367767E+02 | -9.8766846E+01 |
| 6 | 1.3508711E+01 | -8.075365E+00 | -5.8106217E+00 | 3.9388932E+00 | 1.7658702E+00 | 4.1933337E+00 | -8.8144865E+00 |
| 7 | -8.1807402E-01 | -2.8775394E-01 | 7.6972584E-01 | -3.3121303E-01 | -6.6778308E-02 | 1.4422193E-01 | -4.8070072E-02 |
| 8 | -1.225416E+01 | 9.4197398E+00 | -5.4699064E+00 | 1.63468E+00 | 7.3836421E-02 | 1.6029368E-02 | -2.4072519E-01 |
| 9 | 1.029737E-01 | 5.5041402E-02 | -4.7113672E-02 | 1.3827338E-02 | 2.0858623E-03 | -5.4618365E-04 | -1.6509934E-03 |
| 10 | 2.2928336E-02 | 5.8175333E-03 | -7.7556085E-03 | 1.0922126E-04 | 1.0757796E-03 | -3.716117E-05 | -1.5545326E-04 |
| 11 | -4.3303095E-03 | -3.162081E-03 | 2.8880576E-03 | -9.6968859E-04 | 6.7008595E-05 | -4.0741827E-05 | 4.4484475E-05 |

| surface | A17 | A18 |
|---|---|---|
| 2 | 4.2468422E+01 | -1.2671572E+01 |
| 3 | -6.3117794E+01 | 2.05743E+01 |
| 4 | -7.8600554E+01 | 1.168319E+01 |
| 5 | 2.8344015E+01 | -1.3900572E+00 |
| 6 | 5.0853395E+00 | -1.0502146E+00 |
| 7 | -1.0077295E-02 | 4.9201423E-03 |
| 8 | 1.3420231E-01 | -2.2707237E-02 |
| 9 | 7.987948E-04 | -1.0608316E-04 |
| 10 | 4.3839237E-05 | -3.6699768E-06 |
| 11 | -1.2244325E-05 | 1.0668768E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.367 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.02 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: radii, thicknesses,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
