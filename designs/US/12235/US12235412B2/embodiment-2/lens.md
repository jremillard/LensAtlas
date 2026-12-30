# Lens for a time-of-flight camera, 4 elements, F/1.1

- lens: US12235412B2/embodiment-2
- source: US12235412B2
- example: Embodiment 2, in text.md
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
| 1 | 1.841 | 0.85 | 1.641 / 19.5 | element 1, asphere |
| 2 | 6.1 | 0.3 | air | asphere |
| 3 | 20.505 | 0.49 | 1.594 / 25.9 | element 2, asphere |
| 4 | 24.111 | 0.39 | air | asphere |
| 5 | -2.665 | 0.38 | 1.641 / 19.5 | element 3, asphere |
| 6 | -2.451 | 0.05 | air | asphere |
| 7 | 1.121 | 0.52 | 1.594 / 25.9 | element 4, asphere |
| 8 | 1.131 | 0.32 | air | asphere |
| 9 | infinity | 0.21 | 1.508 / 64.2 | filter |
| 10 | infinity | 0.4417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.39642 | -7.477E-02 | 4.6838E-01 | -1.67143E+00 | 3.5348E+00 | -4.67559E+00 | 3.88768E+00 | -1.976E+00 | 5.606E-01 | -6.809E-02 |
| 2 | 21.0108 | -1.343E-02 | -2.5334E-01 | 8.5504E-01 | -1.95246E+00 | 2.7274E+00 | -2.37879E+00 | 1.26728E+00 | -3.7704E-01 | 4.775E-02 |
| 3 | 98.8169 | -1.2535E-01 | 5.2993E-01 | -3.06421E+00 | 8.95757E+00 | -1.57772E+01 | 1.7308E+01 | -1.1516E+01 | 4.2502E+00 | -6.6807E-01 |
| 4 | 0 | 1.2036E-01 | -7.4112E-01 | 2.58185E+00 | -6.33338E+00 | 9.90213E+00 | -9.8152E+00 | 6.01705E+00 | -2.0902E+00 | 3.1499E-01 |
| 5 | -50.5861 | 2.119E-01 | -2.1491E-01 | -5.2979E-01 | 3.39498E+00 | -8.43902E+00 | 1.13118E+01 | -8.60528E+00 | 3.46165E+00 | -5.6763E-01 |
| 6 | 1.34933 | -2.4326E-01 | 1.98423E+00 | -7.00032E+00 | 1.62098E+01 | -2.4478E+01 | 2.34989E+01 | -1.38017E+01 | 4.51195E+00 | -6.2636E-01 |
| 7 | -9.34444 | -6.175E-02 | 2.227E-02 | -2.8139E-01 | 6.2854E-01 | -7.1673E-01 | 4.5891E-01 | -1.6466E-01 | 3.096E-02 | -2.38E-03 |
| 8 | -2.42431 | -2.0821E-01 | 1.2507E-01 | -2.981E-02 | -4.132E-02 | 4.827E-02 | -2.52E-02 | 7.37E-03 | -1.16E-03 | 8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e3 | focal length of element 3 |  | -28.5714 | mm | 0.49 | printed | power P3 in the text of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those at 940 nm, the wavelength the lens is made for; the Abbe numbers are for
  visible light.
- **Image distance:** the table puts the image 1.03 mm behind the filter. There the rays do not meet
  (blur 0.25 mm). They meet at 0.442 mm, and nearly the same distance (0.44 to 0.45 mm) comes out
  for all five embodiments. That distance is used here; the printed one is taken to be wrong.
- The patent prints no focal length. From the table it is 2.737 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
