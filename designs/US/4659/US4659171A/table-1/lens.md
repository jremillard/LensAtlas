# Infrared zoom telescope for a thermal camera, 2x to 10x

- lens: US4659171A/table-1
- source: US4659171A
- example: Table I, Fig. 1, in text.md
- type: infrared telescope
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 10
- reading: AI

## Description

A telescope of ten infrared lenses in front of the scanner of a thermal camera, by Barr & Stroud.
Two groups move on their own carriages. This changes the magnification five times and also keeps the
picture sharp when the temperature changes. All surfaces are spheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index of germanium at 10 µm is not printed. 4.00323 is used, from tables of the
  material. Zinc selenide is printed: 2.40653.
- The patent lists the surfaces from the eye side. Here the light comes from the scene, so the order
  is turned round and the radii change their sign.

## System

- Object at infinity.
- Stop: 33.21 behind surface 20, as printed in the patent. It is the exit pupil.
- Aperture: see the table.
- Half field: see the table.
- No image: the light leaves the telescope parallel.

| position | angular magnification | d2 | d6 | d8 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 2 | 45.58 | 24.78 | 47.14 | 28.8 | 12.1 |
| 2 | 4 | 68.36 | 13.25 | 35.89 | 57.6 | 6.12 |
| 3 | 6 | 75.94 | 17 | 24.56 | 86.4 | 4.09 |
| 4 | 8 | 78.75 | 24.25 | 14.5 | 115.2 | 3.07 |
| 5 | 10 | 79.69 | 32.16 | 5.65 | 144 | 2.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.6 | 13.5 | 4.00323 | germanium |
| 2 | 235.46 | d2 | air |  |
| 3 | 1010.46 | 2.3 | 2.40653 | zinc selenide |
| 4 | 303.94 | 2.3 | air |  |
| 5 | 256.79 | 2.3 | 4.00323 | germanium |
| 6 | 122.78 | d6 | air |  |
| 7 | -151.64 | 2.3 | 4.00323 | germanium |
| 8 | 1986.54 | d8 | air |  |
| 9 | -636.75 | 4.4 | 4.00323 | germanium |
| 10 | -176.02 | 0.5 | air |  |
| 11 | 78.31 | 5.1 | 4.00323 | germanium |
| 12 | 132.08 | 12.82 | air |  |
| 13 | 525.64 | 2.5 | 4.00323 | germanium |
| 14 | 233.38 | 73.92 | air |  |
| 15 | -34.19 | 10.07 | 4.00323 | germanium |
| 16 | -38.61 | 0.5 | air |  |
| 17 | -14792.96 | 3.8 | 4.00323 | germanium |
| 18 | -246.13 | 0.5 | air |  |
| 19 | 56.9 | 3.3 | 4.00323 | germanium |
| 20 | 68.58 | 33.21 | air |  |

Materials are given by their refractive index at 10 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the exit pupil 33.21 mm behind the last surface | 2 |  | 0.008 | printed | Table I, text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the exit pupil 33.21 mm behind the last surface | 4 |  | 0.016 | printed | Table I, text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the exit pupil 33.21 mm behind the last surface | 6 |  | 0.024 | printed | Table I, text.md |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the exit pupil 33.21 mm behind the last surface | 8 |  | 0.032 | printed | Table I, text.md |
| gamma_5 | angular magnification, absolute value | position 5, small angles, seen from the exit pupil 33.21 mm behind the last surface | 10 |  | 0.04 | printed | Table I, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed pupil diameter is 14.4 mm and the printed field 46.4 degrees (full angle), both on the
  side of the scanner. The entrance pupil and the half field in the table are calculated with the
  magnification.
- Calculated: the light leaves with -0.26, -0.05, 0.18, 0.24, -0.24 diopters in the positions 1 to
  5.
- With this index of germanium all five magnifications come out within 0.03 percent.
- The column "maximum aperture diameter" of the patent gives half diameters: with the printed pupil
  and field the light needs twice as much at every surface.
- The patent leaves out surfaces 7 and 8 in this table: the first telescope has no lens D.
- The table was read by an AI from the text of the patent and traced before it was taken.
