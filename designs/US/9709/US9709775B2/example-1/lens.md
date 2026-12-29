# Miniature camera lens, 6 elements, 3.054 mm, f/2.41

- lens: US9709775B2/example-1
- source: US9709775B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.054
- f_number: 2.41
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.054 mm at f/2.41, with a half field of 40.9 degrees.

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
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.109 | air | stop |
| 2 | 1.48851 | 0.481 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 3.39432 | 0.189 | air | asphere |
| 4 | 2.39108 | 0.262 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 1.67779 | 0.178 | air | asphere |
| 6 | 5.64713 | 0.395 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 8.54563 | 0.169 | air | asphere |
| 8 | -14.70415 | 0.4 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.83298 | 0.1 | air | asphere |
| 10 | -2.22716 | 0.325 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -2.42944 | 0.112 | air | asphere |
| 12 | -32.65383 | 0.275 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.92208 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.62346485 | -1.2307959E-02 | 9.3315008E-02 | -1.4942742E-01 | 3.7131897E-01 | -4.8596469E-01 | 3.2008593E-01 | -1.9990218E-01 |
| 3 | -3.6172858 | -1.078895E-02 | -2.2417532E-01 | 4.6279801E-01 | -1.2045159E+00 | 9.7831456E-01 | 3.3120997E-01 | -8.8537235E-01 |
| 4 | 5.811485 | 4.2859127E-02 | -8.8181817E-01 | 1.6328721E+00 | -3.8535568E+00 | 4.0760826E+00 | -2.6512212E+00 | 1.6578776E+00 |
| 5 | -28.665192 | 6.6559934E-02 | -8.376063E-02 | 2.3719014E+00 | -1.0628656E+01 | 1.9908455E+01 | -2.0436752E+01 | 1.1635578E+01 |
| 6 | 2.9389929 | -3.4157587E-02 | 2.7037317E-01 | -1.7483469E+00 | 3.7590628E+00 | -1.0881619E+00 | -5.6019946E+00 | 6.9320804E+00 |
| 7 | 32.248187 | -7.4744334E-02 | 4.2071241E-01 | -3.0741293E+00 | 7.434463E+00 | -1.0532994E+01 | 9.160032E+00 | -4.5468708E+00 |
| 8 | -9.6027486 | 1.826802E-02 | -1.2878481E-01 | 3.8218464E-01 | -6.4630278E-01 | 4.7290273E-01 | -1.225034E-01 | -1.3122944E-01 |
| 9 | -3.6910056 | 1.5052835E-01 | -4.2518864E-02 | -5.5875708E-01 | 2.062496E+00 | -3.4304983E+00 | 3.4178769E+00 | -1.8533026E+00 |
| 10 | -6.5998956 | 2.5756464E-01 | 7.018663E-02 | -3.8390564E-01 | -1.9775822E-03 | 1.4513416E-01 | -4.8811676E-03 | 1.5207812E-02 |
| 11 | -15.125479 | 1.5894913E-01 | -7.1988189E-02 | -1.1788154E-01 | 6.3492697E-02 | 2.737163E-03 | 4.5987453E-03 | -3.0755726E-03 |
| 12 | 8.0340852 | -6.7808646E-02 | -2.5437722E-01 | 3.3050373E-01 | -7.9359956E-02 | -5.6320755E-02 | 3.6818926E-02 | -6.3771971E-03 |
| 13 | -5.9846651 | -1.3179047E-01 | -8.1475897E-02 | 2.5315519E-01 | -2.198215E-01 | 6.2033406E-02 | 2.4349267E-02 | -2.0390224E-02 |

| surface | A10 |
|---|---|
| 2 | 8.4168591E-02 |
| 3 | 3.1378939E-01 |
| 4 | -4.1656627E-01 |
| 5 | -2.8502725E+00 |
| 6 | -2.5052533E+00 |
| 7 | 1.0192941E+00 |
| 8 | 7.892589E-02 |
| 9 | 4.0172121E-01 |
| 10 | -1.8986309E-02 |
| 11 | -1.6257539E-04 |
| 12 | 4.91056E-05 |
| 13 | 3.7795065E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.054 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.995 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.109.
