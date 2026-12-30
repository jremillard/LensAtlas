# Lens for a time-of-flight camera, 4 elements, F/1.1

- lens: US12235412B2/embodiment-4
- source: US12235412B2
- example: Embodiment 4, in text.md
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
| 1 | 1.838 | 0.71 | 1.641 / 19.5 | element 1, asphere |
| 2 | 7.155 | 0.41 | air | asphere |
| 3 | infinity | 0.39 | 1.594 / 25.9 | element 2, asphere |
| 4 | infinity | 0.34 | air | asphere |
| 5 | -2.192 | 0.38 | 1.641 / 19.5 | element 3, asphere |
| 6 | -2.554 | 0.05 | air | asphere |
| 7 | 1.004 | 0.54 | 1.594 / 25.9 | element 4, asphere |
| 8 | 1.11 | 0.35 | air | asphere |
| 9 | infinity | 0.21 | 1.508 / 64.2 | filter |
| 10 | infinity | 0.4456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.69143 | -7.229E-02 | 4.5977E-01 | -1.67113E+00 | 3.53336E+00 | -4.6774E+00 | 3.887E+00 | -1.97575E+00 | 5.606E-01 | -6.809E-02 |
| 2 | 28.0264 | -2.452E-02 | -2.4608E-01 | 8.5367E-01 | -1.95499E+00 | 2.72677E+00 | -2.37795E+00 | 1.2674E+00 | -3.7704E-01 | 4.775E-02 |
| 3 | 98.8169 | -1.4011E-01 | 5.4093E-01 | -3.04202E+00 | 8.96281E+00 | -1.57827E+01 | 1.7308E+01 | -1.1516E+01 | 4.2502E+00 | -6.6807E-01 |
| 4 | 0 | 1.443E-01 | -7.767E-01 | 2.60768E+00 | -6.30569E+00 | 9.8809E+00 | -9.81519E+00 | 6.01705E+00 | -2.0902E+00 | 3.1499E-01 |
| 5 | -33.9695 | 2.3044E-01 | -2.3802E-01 | -5.57E-01 | 3.43515E+00 | -8.45566E+00 | 1.13118E+01 | -8.60528E+00 | 3.46165E+00 | -5.6763E-01 |
| 6 | 1.20745 | -2.7709E-01 | 1.99293E+00 | -7.006E+00 | 1.62054E+01 | -2.44739E+01 | 2.34963E+01 | -1.38002E+01 | 4.51195E+00 | -6.2636E-01 |
| 7 | -7.55137 | -4.462E-02 | 1.452E-02 | -2.7997E-01 | 6.2851E-01 | -7.1657E-01 | 4.5888E-01 | -1.6472E-01 | 3.096E-02 | -2.37E-03 |
| 8 | -0.80266 | -3.1987E-01 | 1.4864E-01 | -3.343E-02 | -4.127E-02 | 4.819E-02 | -2.516E-02 | 7.38E-03 | -1.16E-03 | 8E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e3 | focal length of element 3 |  | -50 | mm | 1.5 | printed | power P3 in the text of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those at 940 nm, the wavelength the lens is made for; the Abbe numbers are for
  visible light.
- **Image distance:** the table puts the image 1.01 mm behind the filter. There the rays do not meet
  (blur 0.25 mm). They meet at 0.446 mm, and nearly the same distance (0.44 to 0.45 mm) comes out
  for all five embodiments. That distance is used here; the printed one is taken to be wrong.
- The patent prints no focal length. From the table it is 2.664 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
