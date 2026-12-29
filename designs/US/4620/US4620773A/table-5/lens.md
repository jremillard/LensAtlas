# Projection television lens, F/0.9, glass lens in the middle

- lens: US4620773A/table-5
- source: US4620773A
- example: Tables 5 and 6, FIG. 8, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 0.9
- magnification: -0.10341
- wavelength_um: 0.545
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Hitachi. The strongest lens is glass, so that heat hardly changes the focus. The other three are
plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The patent prints no Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is CC and A4 to A10 are AD to AG of the patent.

## System

- Object at a distance of 1230.361 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 133.7.
- Field: image heights up to 61.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 364.876 | 10 | 1.4936 | asphere |
| 2 | -734.887 | 120 | air |  |
| 3 | 92.869 | 32 | 1.5403 |  |
| 4 | 697.941 | 12.16 | air |  |
| 5 | 95.724 | 20 | 1.4936 | asphere |
| 6 | 635.924 | 50.019 | air | asphere |
| 7 | -74.495 | 3 | 1.4936 | asphere |
| 8 | infinity | 11.53917 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.67 | -1.208E-08 | -1.366E-11 | 2.585E-15 | -1.869E-19 |
| 5 | 0 | 3.297E-07 | 5.366E-11 | 3.668E-15 | 1.278E-17 |
| 6 | 0 | 1.084E-06 | -5.694E-10 | 3.706E-13 | -6.661E-17 |
| 7 | -0.3 | -3.666E-06 | 7.146E-10 | 2.208E-13 | -1.362E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.10341 |  | 0.000414 | printed | text (30) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the tube. Here the light is traced from the screen to the tube,
  so the order and the signs are turned round. Surface 1 here is S8 of the patent.
- Wavelength: not printed. The index 1.4936 of acrylic is that of green light, about 545 nm.
- Object distance and last thickness: calculated for the magnification 9.67 of the text, with air
  behind the lens. In the patent the space up to the tube is filled with a clear gel of index 1.4 to
  1.6, its thickness is not printed.
- The patent prints no focal length for this lens; the table gives 120.3 mm. The aspheric terms are
  right: with them rays up to the full aperture meet within 1.1 mm.
- Aperture: focal length calculated from the table divided by the printed F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text names a picture of 4.8 inches on the tube. Half of it is 61 mm.
