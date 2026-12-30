# Lens for a time-of-flight camera, 4 elements, F/1.1

- lens: US12235412B2/embodiment-5
- source: US12235412B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.1
- half_field_deg: not given
- wavelength_um: 0.94
- reading: AI

## Description

A small lens by Sekonix that catches much infrared light (940 nm) for a camera that measures
distances by the time of flight. It has 4 plastic elements with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 1.1 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: at the paraxial focus. The printed distance does not fit, see the notes.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.841 | 0.77 | 1.641 / 19.5 | element 1, asphere |
| 2 | 6.538 | 0.4 | air | asphere |
| 3 | infinity | 0.47 | 1.594 / 25.9 | element 2, asphere |
| 4 | infinity | 0.31 | air | asphere |
| 5 | -2.656 | 0.31 | 1.641 / 19.5 | element 3, asphere |
| 6 | -2.756 | 0.09 | air | asphere |
| 7 | 1.099 | 0.56 | 1.594 / 25.9 | element 4, asphere |
| 8 | 1.19 | 0.31 | air | asphere |
| 9 | infinity | 0.21 | 1.508 / 64.2 | filter |
| 10 | infinity | 0.4474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.63171 | -7.117E-02 | 4.6302E-01 | -1.66929E+00 | 3.53482E+00 | -4.67662E+00 | 3.8871E+00 | -1.97575E+00 | 5.606E-01 | -6.809E-02 |
| 2 | 24.2445 | -1.992E-02 | -2.4384E-01 | 8.5402E-01 | -1.95491E+00 | 2.72678E+00 | -2.3781E+00 | 1.26728E+00 | -3.7704E-01 | 4.775E-02 |
| 3 | 98.8169 | -1.6237E-01 | 5.4038E-01 | -3.05206E+00 | 8.95983E+00 | -1.57817E+01 | 1.7308E+01 | -1.1516E+01 | 4.2502E+00 | -6.6807E-01 |
| 4 | 0 | 1.167E-01 | -8.0223E-01 | 2.60367E+00 | -6.30403E+00 | 9.88801E+00 | -9.8152E+00 | 6.01705E+00 | -2.0902E+00 | 3.1499E-01 |
| 5 | -52.4685 | 2.9169E-01 | -2.4739E-01 | -5.7583E-01 | 3.42932E+00 | -8.43902E+00 | 1.13118E+01 | -8.60528E+00 | 3.46165E+00 | -5.6763E-01 |
| 6 | -0.24299 | -2.1656E-01 | 1.99144E+00 | -7.0324E+00 | 1.62042E+01 | -2.44693E+01 | 2.34989E+01 | -1.38017E+01 | 4.51195E+00 | -6.2636E-01 |
| 7 | -9.0782 | -6.164E-02 | 1.19E-02 | -2.7949E-01 | 6.2924E-01 | -7.1631E-01 | 4.5899E-01 | -1.6474E-01 | 3.093E-02 | -2.37E-03 |
| 8 | -0.86422 | -3.0636E-01 | 1.4502E-01 | -3.258E-02 | -4.105E-02 | 4.817E-02 | -2.518E-02 | 7.38E-03 | -1.16E-03 | 8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e3 | focal length of element 3 |  | 500 | mm | 150 | printed | power P3 in the text of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those at 940 nm, the wavelength the lens is made for; the Abbe numbers are for
  visible light.
- **Image distance:** the table puts the image 0.92 mm behind the filter. There the rays do not meet
  (blur 0.25 mm). They meet at 0.447 mm, and nearly the same distance (0.44 to 0.45 mm) comes out
  for all five embodiments. That distance is used here; the printed one is taken to be wrong.
- The patent prints no focal length. From the table it is 2.693 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
