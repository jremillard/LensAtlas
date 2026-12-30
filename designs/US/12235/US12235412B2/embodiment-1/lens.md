# Lens for a time-of-flight camera, 4 elements, F/1.1

- lens: US12235412B2/embodiment-1
- source: US12235412B2
- example: Embodiment 1, in text.md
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
| 1 | 1.834 | 0.82 | 1.641 / 19.5 | element 1, asphere |
| 2 | 6.361 | 0.42 | air | asphere |
| 3 | infinity | 0.49 | 1.594 / 25.9 | element 2, asphere |
| 4 | infinity | 0.3 | air | asphere |
| 5 | -2.025 | 0.32 | 1.641 / 19.5 | element 3, asphere |
| 6 | -2.332 | 0.05 | air | asphere |
| 7 | 1.039 | 0.57 | 1.594 / 25.9 | element 4, asphere |
| 8 | 1.154 | 0.32 | air | asphere |
| 9 | infinity | 0.21 | 1.508 / 64.2 | filter |
| 10 | infinity | 0.4399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.59803 | -7.065E-02 | 4.6437E-01 | -1.66891E+00 | 3.53484E+00 | -4.67651E+00 | 3.88738E+00 | -1.97575E+00 | 5.606E-01 | -6.809E-02 |
| 2 | 22.7759 | -1.815E-02 | -2.4304E-01 | 8.5404E-01 | -1.95501E+00 | 2.72678E+00 | -2.378E+00 | 1.26728E+00 | -3.7704E-01 | 4.775E-02 |
| 3 | 98.8169 | -1.6329E-01 | 5.4031E-01 | -3.05026E+00 | 8.96141E+00 | -1.57828E+01 | 1.7308E+01 | -1.1516E+01 | 4.2502E+00 | -6.6807E-01 |
| 4 | 0 | 1.2552E-01 | -8.005E-01 | 2.60229E+00 | -6.30524E+00 | 9.88818E+00 | -9.8152E+00 | 6.01705E+00 | -2.0902E+00 | 3.1499E-01 |
| 5 | -35.551 | 2.7841E-01 | -2.4362E-01 | -5.8314E-01 | 3.43089E+00 | -8.43902E+00 | 1.13118E+01 | -8.60528E+00 | 3.46165E+00 | -5.6763E-01 |
| 6 | -0.24053 | -2.1818E-01 | 1.98612E+00 | -7.0287E+00 | 1.62036E+01 | -2.44694E+01 | 2.34989E+01 | -1.38017E+01 | 4.51195E+00 | -6.2636E-01 |
| 7 | -8.3812 | -5.993E-02 | 1.525E-02 | -2.7928E-01 | 6.2881E-01 | -7.1698E-01 | 4.589E-01 | -1.6972E-01 | 3.095E-02 | -2.37E-03 |
| 8 | -0.78365 | -3.2068E-01 | 1.4889E-01 | -3.319E-02 | -4.126E-02 | 4.815E-02 | -2.517E-02 | 7.38E-03 | -1.16E-03 | 8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e3 | focal length of element 3 |  | -50 | mm | 1.5 | printed | power P3 in the text of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those at 940 nm, the wavelength the lens is made for; the Abbe numbers are for
  visible light.
- **Image distance:** the table puts the image 0.91 mm behind the filter. There the rays do not meet
  (blur 0.25 mm). They meet at 0.440 mm, and nearly the same distance (0.44 to 0.45 mm) comes out
  for all five embodiments. That distance is used here; the printed one is taken to be wrong.
- The patent prints no focal length. From the table it is 2.725 mm.
- **Misprints:** in table 2 the digit 4 is printed as 9 at four places: surface 7, A14 0.95890;
  surface 8, A6 0.19889, A10 -0.09126, A12 0.09815. The other four embodiments have 0.4589, 0.145 to
  0.151, -0.041 to -0.042 and 0.048 there. The numbers with 4 are used; only with them do the rays
  of the outer field meet (0.03 mm, against 0.6 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
