# Projection television lens, 117.4 mm F/0.95, first version

- lens: US4620773A/table-1
- source: US4620773A
- example: Tables 1 and 2, FIG. 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 117.4
- f_number: 0.95
- magnification: -0.114943
- wavelength_um: 0.545
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Hitachi. Four lenses with four aspheric surfaces, three of them plastic-like acrylic. The large gap
in the middle leaves room for a mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The patent prints no Abbe
  number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is CC and A4 to A10 are AD to AG of the patent.

## System

- Object at a distance of 1114.96 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 63.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.74 | 10 | 1.4934 | asphere |
| 2 | infinity | 115 | air |  |
| 3 | 94.126 | 32 | 1.4934 | asphere |
| 4 | -230 | 1.1 | air |  |
| 5 | 80.8 | 20 | 1.4934 |  |
| 6 | 100 | 52 | air | asphere |
| 7 | -64 | 5 | 1.4934 | asphere |
| 8 | infinity | 14.9495 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.4255 | -3.5287E-08 | -2.3657E-11 | 4.2062E-15 | -4.0562E-19 |
| 3 | 0 | 1.604E-08 | 2.0191E-11 | -1.3966E-14 | 9.6989E-19 |
| 6 | 0 | 8.668E-07 | -7.1927E-10 | 4.6958E-13 | -1.1984E-16 |
| 7 | 0.4783 | -1.766E-07 | -5.0111E-10 | -3.1723E-13 | -1.104E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117.4 | mm | 0.47 | printed | text |
| magnification | magnification | paraxial | -0.114943 |  | 0.0005 | printed | text, FIGS. 3 and 4: 8.7 times |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the tube. Here the light is traced from the screen to the tube,
  so the order and the signs are turned round. Surface 1 here is S8 of the patent.
- Wavelength: not printed. The index 1.4936 of acrylic is that of green light, about 545 nm.
- Object distance and last thickness: calculated for the magnification 8.7 of FIGS. 3 and 4, with
  air behind the lens. The patent prints no distance to the tube for this version.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: FIGS. 3 and 4 show the errors for heights up to 63.5 mm on the tube.
