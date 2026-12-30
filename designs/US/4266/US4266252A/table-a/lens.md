# Symmetrical lens of a flat-bed document scanner, 10 elements, 1 : 1

- lens: US4266252A/table-a
- source: US4266252A
- example: Table A
- type: reproduction lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for scanning documents with a turning mirror, by Mead. Six lenses around the middle and two
doublets outside form two equal halves with parallel light between them. The first doublet moves
with the mirror, so that every line of the flat original stays in focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at a distance of 1014.6639 from surface 1.
- Stop: surface 11.
- Aperture: 85.09 mm diameter at the stop.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d4 | bf |
|---|---|---|
| 1 | 6.35 | 1014.664 |
| 2 | 23.9522 | 1014.663 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4837.938 | 6.35 | 1.64769 / 33.85 | element 1 |
| 2 | 460.9846 | 0.0762 | air |  |
| 3 | 472.71178 | 7.62 | 1.62041 / 60.33 | element 2 |
| 4 | -657.606 | d4 | air |  |
| 5 | 164.4904 | 8.89 | 1.6516 / 58.52 | element 3 |
| 6 | 493.3188 | 5.08 | air |  |
| 7 | 125.7046 | 15.24 | 1.60562 / 43.93 | element 4 |
| 8 | 101.4222 | 16.383 | air |  |
| 9 | -463.1436 | 6.35 | 1.53172 / 48.76 | element 5 |
| 10 | 463.1436 | 3.81 | air |  |
| 11 | infinity | 3.81 | air | stop |
| 12 | -463.1436 | 6.35 | 1.53172 / 48.76 | element 6 |
| 13 | 463.1436 | 16.383 | air |  |
| 14 | -101.4222 | 15.24 | 1.60562 / 43.93 | element 7 |
| 15 | -125.7046 | 5.08 | air |  |
| 16 | -493.3188 | 8.89 | 1.6516 / 58.52 | element 8 |
| 17 | -164.4904 | 6.35 | air |  |
| 18 | 657.606 | 7.62 | 1.62041 / 60.33 | element 9 |
| 19 | -472.71178 | 0.0762 | air |  |
| 20 | -460.9846 | 6.35 | 1.64769 / 33.85 | element 10 |
| 21 | -4837.938 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | text before table A |
| magnification_2 | magnification | position 2 | -1 |  | 0.004 | printed | text before table A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one half. The text says that the inner six lenses are symmetrical and the two
  doublets are identical.
- S_1 to S_3 are taken as the spaces from the plane of symmetry outward: S_1 between the two hollow
  lenses, then S_2 and S_3. Read so, each half brings parallel light to a point within 0.1
  wavelengths, 39.95 inches behind the last lens.
- The text says that each half has a focal length of about 40 inches. The focal length of a half
  comes out at 34.6 inches; the distance to the document and to the sensor is 39.95 inches, which is
  probably meant.
- Position 1 is the symmetrical one, with S_6 = 0.250. Position 2 has S_6 = 0.943. The object
  distance is not printed; it is calculated for a magnification of 1 : 1 and stays the same measured
  from the moving doublet.
- Stop: put in the plane of symmetry. The patent calls the two inner lenses, 3.35 inches wide, the
  ones that limit the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
