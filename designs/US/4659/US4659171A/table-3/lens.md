# Infrared zoom telescope for a thermal camera, 2.65x to 13.25x

- lens: US4659171A/table-3
- source: US4659171A
- example: Table III, Fig. 3, in text.md
- type: infrared telescope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 10
- reading: AI

## Description

A telescope of eleven infrared lenses in front of the scanner of a thermal camera, by Barr & Stroud.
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
- Stop: 19.5 behind surface 22, as printed in the patent. It is the exit pupil.
- Aperture: see the table.
- Half field: see the table.
- No image: the light leaves the telescope parallel.

| position | angular magnification | d2 | d6 | d8 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 2.65 | 46.38 | 23.54 | 47.58 | 26.5 | 15.33 |
| 2 | 5.3 | 68.88 | 12.66 | 35.96 | 53 | 7.81 |
| 3 | 7.95 | 76.25 | 16.86 | 24.39 | 79.5 | 5.22 |
| 4 | 10.6 | 78.93 | 24.38 | 14.19 | 106 | 3.92 |
| 5 | 13.25 | 79.81 | 32.44 | 5.25 | 132.5 | 3.14 |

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
| 9 | -1109.73 | 4.7 | 4.00323 | germanium |
| 10 | -180.34 | 0.5 | air |  |
| 11 | 73.17 | 5.2 | 4.00323 | germanium |
| 12 | 113.54 | 6.76 | air |  |
| 13 | 761.11 | 2.5 | 4.00323 | germanium |
| 14 | 201.68 | 25.36 | air |  |
| 15 | 662.43 | 3.5 | 4.00323 | germanium |
| 16 | -825.5 | 49.46 | air |  |
| 17 | -23.04 | 7.27 | 4.00323 | germanium |
| 18 | -28.17 | 0.5 | air |  |
| 19 | 2583.94 | 3.6 | 4.00323 | germanium |
| 20 | -163.58 | 0.5 | air |  |
| 21 | 37.97 | 3.8 | 4.00323 | germanium |
| 22 | 47.12 | 19.5 | air |  |

Materials are given by their refractive index at 10 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the exit pupil 19.5 mm behind the last surface | 2.65 |  | 0.0106 | printed | Table III, text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the exit pupil 19.5 mm behind the last surface | 5.3 |  | 0.0212 | printed | Table III, text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the exit pupil 19.5 mm behind the last surface | 7.95 |  | 0.0318 | printed | Table III, text.md |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the exit pupil 19.5 mm behind the last surface | 10.6 |  | 0.0424 | printed | Table III, text.md |
| gamma_5 | angular magnification, absolute value | position 5, small angles, seen from the exit pupil 19.5 mm behind the last surface | 13.25 |  | 0.053 | printed | Table III, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed pupil diameter is 10 mm and the printed field 72 degrees (full angle), both on the
  side of the scanner. The entrance pupil and the half field in the table are calculated with the
  magnification.
- Calculated: the light leaves with -0.21, 0.08, 0.37, 0.40, -0.34 diopters in the positions 1 to 5.
- With this index of germanium all five magnifications come out within 0.03 percent.
- The column "maximum aperture diameter" of the patent gives half diameters: with the printed pupil
  and field the light needs twice as much at every surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
