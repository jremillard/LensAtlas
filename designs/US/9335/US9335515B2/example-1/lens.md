# Miniature camera lens, 5 elements, 3.636 mm

- lens: US9335515B2/example-1
- source: US9335515B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.636
- f_number: 2.35
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.636 mm.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.19954 | 0.522 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.82207 | 0.186 | air | asphere |
| 4 | -6.43856 | 0.271 | 1.634 / 23.8 | element 2, asphere |
| 5 | 34.78545 | 0.262 | air | asphere |
| 6 | -4.24759 | 0.386 | 1.634 / 23.8 | element 3, asphere |
| 7 | -57.28966 | 0.246 | air | asphere |
| 8 | -2.77406 | 0.273 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.02032 | 0.433 | air | asphere |
| 10 | -2.1587 | 0.861 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.86799 | 0.372 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.162767 | 3.8480159E-01 | -3.46355E-01 | 5.8789101E-01 | -5.6198333E-01 | 3.2480639E-01 | 4.4469498E-02 |
| 3 | -5.997686 | 5.9761315E-02 | 6.9662691E-02 | -3.6112588E-01 | 8.9186179E-01 | -4.3781974E-01 | -4.4961287E-01 |
| 4 | -39.50324 | 1.418516E-01 | -4.8341558E-02 | 1.8110337E-01 | -1.4283424E+00 | 3.8591873E+00 | -3.9194706E+00 |
| 5 | -105.1684 | 1.8667984E-01 | -5.824227E-02 | 3.2252165E-01 | -5.8586671E-01 | 1.3841629E+00 | -7.4961301E-01 |
| 6 | 0 | -2.0634227E-01 | -3.24811E-01 | 8.2687807E-01 | -9.599258E-01 | 9.5829837E-01 | 0 |
| 7 | 0 | -1.3482881E-01 | -1.9433433E-01 | 2.5628969E-01 | -1.3162879E-01 | 9.0937251E-02 | 0 |
| 8 | 5.297666 | 4.7350411E-02 | 4.8237336E-02 | -5.8124887E-01 | 9.1052483E-01 | -6.7582867E-01 | 2.4979811E-01 |
| 9 | -3.83918 | -2.2704741E-01 | 3.3211975E-01 | -3.9901521E-01 | 2.4826257E-01 | -5.8069922E-02 | 1.2148345E-02 |
| 10 | -4.653181 | -2.5967139E-02 | -3.1598873E-02 | 2.2743897E-02 | -2.6740347E-03 | -3.9931337E-04 | 6.8218135E-05 |
| 11 | -0.4405422 | -9.6467957E-02 | 3.2494777E-02 | -1.487866E-02 | 4.6947964E-03 | -8.1533907E-04 | 5.6526181E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.636 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.662 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: radii, thicknesses,
  stop.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
