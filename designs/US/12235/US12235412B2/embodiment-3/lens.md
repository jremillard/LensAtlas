# Lens for a time-of-flight camera, 4 elements, F/1.1

- lens: US12235412B2/embodiment-3
- source: US12235412B2
- example: Embodiment 3, in text.md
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
| 1 | 1.814 | 0.85 | 1.641 / 19.5 | element 1, asphere |
| 2 | 6.192 | 0.29 | air | asphere |
| 3 | -443.879 | 0.5 | 1.594 / 25.9 | element 2, asphere |
| 4 | -631.541 | 0.37 | air | asphere |
| 5 | -2.464 | 0.37 | 1.641 / 19.5 | element 3, asphere |
| 6 | -2.447 | 0.05 | air | asphere |
| 7 | 1.085 | 0.52 | 1.594 / 25.9 | element 4, asphere |
| 8 | 1.132 | 0.33 | air | asphere |
| 9 | infinity | 0.21 | 1.508 / 64.2 | filter |
| 10 | infinity | 0.4499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.36745 | -7.431E-02 | 4.6968E-01 | -1.67195E+00 | 3.53478E+00 | -4.67535E+00 | 3.88779E+00 | -1.97614E+00 | 5.6059E-01 | -6.809E-02 |
| 2 | 21.4935 | -1.079E-02 | -2.5158E-01 | 8.5424E-01 | -1.95306E+00 | 2.72714E+00 | -2.37859E+00 | 1.26735E+00 | -3.7703E-01 | 4.775E-02 |
| 3 | 98.8169 | -1.2333E-01 | 5.4414E-01 | -3.06552E+00 | 8.95265E+00 | -1.57752E+01 | 1.73082E+01 | -1.15159E+01 | 4.2502E+00 | -6.6807E-01 |
| 4 | 0 | 1.1862E-01 | -7.1965E-01 | 2.57904E+00 | -6.33909E+00 | 9.90506E+00 | -9.81568E+00 | 6.0168E+00 | -2.0902E+00 | 3.1499E-01 |
| 5 | -40.3042 | 2.1367E-01 | -2.2777E-01 | -5.2315E-01 | 3.39806E+00 | -8.44415E+00 | 1.1311E+01 | -8.60528E+00 | 3.46165E+00 | -5.6763E-01 |
| 6 | 0.82741 | -2.4739E-01 | 1.97464E+00 | -6.9971E+00 | 1.62109E+01 | -2.44831E+01 | 2.35004E+01 | -1.38014E+01 | 4.51195E+00 | -6.2636E-01 |
| 7 | -8.41394 | -5.351E-02 | 2.38E-02 | -2.8105E-01 | 6.2772E-01 | -7.167E-01 | 4.5886E-01 | -1.6465E-01 | 3.098E-02 | -2.39E-03 |
| 8 | -1.52351 | -2.6559E-01 | 1.5075E-01 | -3.491E-02 | -4.173E-02 | 4.847E-02 | -2.52E-02 | 7.39E-03 | -1.16E-03 | 8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e3 | focal length of element 3 |  | 58.8235 | mm | 2.076 | printed | power P3 in the text of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those at 940 nm, the wavelength the lens is made for; the Abbe numbers are for
  visible light.
- **Image distance:** the table puts the image 1.03 mm behind the filter. There the rays do not meet
  (blur 0.25 mm). They meet at 0.450 mm, and nearly the same distance (0.44 to 0.45 mm) comes out
  for all five embodiments. That distance is used here; the printed one is taken to be wrong.
- The patent prints no focal length. From the table it is 2.726 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
