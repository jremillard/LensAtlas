# Television zoom lens with relay converter, converter lens group removed

- lens: US7095563B2/example-3
- source: US7095563B2
- example: Numerical Example 3, in text.md
- type: zoom lens
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a television camera with a converter between the lens and the prism of the camera.
The state in which the anamorphic lens group is taken out. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d7 | d12 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 0.39 | 52.91 | 1.55 | 2.67 | 11.15 |
| 2 | 33.92 | 14.8 | 6.13 |  |  |
| 3 | 49.55 | 3.78 | 1.53 | 3.02 | 0.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1169.481 | 2.4 | 1.81265 / 25.4 |  |
| 2 | 98.429 | 10.83 | 1.51825 / 64.2 |  |
| 3 | -265.17 | 0.2 | air |  |
| 4 | 124.037 | 8.29 | 1.60548 / 60.7 |  |
| 5 | -281.395 | 0.2 | air |  |
| 6 | 51.797 | 6.46 | 1.64254 / 60.1 |  |
| 7 | 97.915 | d7 | air |  |
| 8 | 71.045 | 0.9 | 1.82017 / 46.6 |  |
| 9 | 17.601 | 6.01 | air |  |
| 10 | -21.542 | 0.9 | 1.77621 / 49.6 |  |
| 11 | 18.397 | 4.63 | 1.85501 / 23.9 |  |
| 12 | -4295.134 | d12 | air |  |
| 13 | -27.245 | 0.9 | 1.79013 / 44.2 |  |
| 14 | 31.613 | 3.84 | 1.85501 / 23.9 |  |
| 15 | 1125.345 | d15 | air |  |
| 16 | infinity | 1.6 | air | aperture stop |
| 17 | 10000 | 4.02 | 1.73234 / 54.7 |  |
| 18 | -32.342 | 0.2 | air |  |
| 19 | 107.938 | 3.6 | 1.48915 / 70.2 |  |
| 20 | -121.402 | 0.2 | air |  |
| 21 | 37.891 | 7.17 | 1.48915 / 70.2 |  |
| 22 | -36.452 | 1.2 | 1.83932 / 37.2 |  |
| 23 | 177.431 | 30 | air |  |
| 24 | 48.564 | 4.26 | 1.48915 / 70.2 |  |
| 25 | -193.706 | 0.2 | air |  |
| 26 | -210.911 | 1.2 | 1.83932 / 37.2 |  |
| 27 | 39.96 | 6.49 | 1.48915 / 70.2 |  |
| 28 | -33.683 | 0.2 | air |  |
| 29 | 43.464 | 6.21 | 1.53430 / 48.8 |  |
| 30 | -30.063 | 1.2 | 1.80811 / 46.6 |  |
| 31 | 113.248 | 0.2 | air |  |
| 32 | 56.783 | 2.98 | 1.55098 / 45.8 |  |
| 33 | -10000 | 2.4 | air |  |
| 34 | 118.792 | 1.5 | 1.88815 / 40.8 |  |
| 35 | 23.524 | 7.79 | air |  |
| 36 | -47.979 | 1.5 | 1.88815 / 40.8 |  |
| 37 | -235.16 | 0.2 | air |  |
| 38 | 58.013 | 4.86 | 1.85504 / 23.8 |  |
| 39 | -80.709 | 34.28 | air |  |
| 40 | -24.454 | 1.5 | 1.80642 / 35.0 |  |
| 41 | 68.213 | 6.48 | 1.48915 / 70.2 |  |
| 42 | -44.146 | 0.2 | air |  |
| 43 | -4171.602 | 7.52 | 1.62286 / 60.3 |  |
| 44 | -29.849 | 0.2 | air |  |
| 45 | 42.035 | 5.28 | 1.62286 / 60.3 |  |
| 46 | -10000 | 4 | air |  |
| 47 | infinity | 33 | 1.61170 / 46.4 |  |
| 48 | infinity | 13.2 | 1.51825 / 64.2 |  |
| 49 | infinity | 3.262052 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.409 | mm | 0.0536 | printed | below the table |
| f_2 | focal length | position 2 | 51.358 | mm | 0.205 | printed | below the table |
| f_3 | focal length | position 3 | 196.715 | mm | 0.787 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first 33 surfaces are the zoom lens. The patent prints them again in each of its six tables.
  Where the copies differ, the number that gives the printed focal lengths at all three positions
  was taken: radius of surface 6 51.797 (table 1 prints 51.197), surface 7 97.915 (tables 3 and 5
  print 91.915), surface 9 17.601 (tables 2 to 6 print -17.601).
- Table 3 prints -68.213 and 10000 for the radii of surfaces 41 and 46. The same lenses have 68.213
  and -10000 in tables 1 and 2; only so the printed focal lengths follow.
- The patent traces the lens for an object at 2.5 m, but the printed focal lengths and the steady
  image place belong to a far object.
- The patent prints 22.3 degrees as the full field at the wide end. With the picture size of the
  other examples it would be larger; the number is given as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
