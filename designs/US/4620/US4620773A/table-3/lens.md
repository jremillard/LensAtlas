# Projection television lens, F/0.95, with the face plate of the tube

- lens: US4620773A/table-3
- source: US4620773A
- example: Tables 3 and 4, FIG. 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 0.95
- magnification: -0.10672
- wavelength_um: 0.545
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Hitachi. The table includes the glass face plate of the tube and the distance to the screen. The
large gap in the middle leaves room for a mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The patent prints no Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is CC and A4 to A10 are AD to AG of the patent.

## System

- Object at a distance of 1255.7 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter 128.6.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.7 | 10 | 1.4936 | asphere |
| 2 | infinity | 115 | air |  |
| 3 | 101.1 | 32 | 1.4936 | asphere |
| 4 | -230 | 1.11 | air |  |
| 5 | 80.8 | 20 | 1.4936 |  |
| 6 | 100 | 51 | air | asphere |
| 7 | -64 | 5 | 1.4936 | asphere |
| 8 | infinity | 8.4 | air |  |
| 9 | infinity | 10 | 1.5403 | face plate of the tube |
| 10 | 5000 | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.96 | -3.42E-08 | -2.68E-11 | 4.74E-15 | -4.01E-19 |
| 3 | 0 | 1.16E-07 | -2.94E-11 | 3.76E-16 | -1.99E-19 |
| 6 | 0 | 1.01E-06 | -8.43E-10 | 4.95E-13 | -1.17E-16 |
| 7 | -0.3 | 7.57E-07 | -1.38E-10 | 1.7E-13 | -1.02E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the paraxial image |  | 0 | mm | 0.05 | printed | table: the phosphor is the last surface |

## Printed but not compared

- Focal length 117.4 mm and magnification 9.37: see the notes.

## Notes

- The patent lists the surfaces from the tube. Here the light is traced from the screen to the tube,
  so the order and the signs are turned round. Surface 1 here is S8 of the patent.
- Wavelength: not printed. The index 1.4936 of acrylic is that of green light, about 545 nm.
- The focal length calculated from the table is 122.3 mm, the text says 117.4 mm, the number of the
  first version. With the printed distance of the screen the picture is sharp within 0.01 mm at the
  phosphor, so the table is right.
- The magnification calculated from the table is 9.43, the text says 9.37.
- Claims 3 to 5 print the term AD of surface S2 without its minus sign. The sign of Table 4 is used.
- Aperture: focal length calculated from the table divided by the printed F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text says that the values of S6 are those with an aperture diaphragm. S6 is surface 3
  here.
