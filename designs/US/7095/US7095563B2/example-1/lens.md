# Television zoom lens with anamorphic converter behind it, 1.32 times

- lens: US7095563B2/example-1
- source: US7095563B2
- example: Numerical Example 1, in text.md
- type: zoom lens
- elements: 31
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a television camera with a converter between the lens and the prism of the camera.
With cylinder lenses that squeeze a wide picture onto a 4:3 sensor. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Cylinder: the radius cell gives the radius in the y-z plane and in the x-z plane.

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d7 | d12 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 0.39 | 52.91 | 1.55 | 2.56 | 23.1 |
| 2 | 33.92 | 14.8 | 6.13 |  |  |
| 3 | 49.55 | 3.78 | 1.53 | 2.9 | 1.65 |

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
| 39 | -80.709 | 3 | air |  |
| 40 | y: infinity, x: 646.757 | 3 | 1.81264 / 25.4 |  |
| 41 | y: infinity, x: -132.193 | 1.5 | 1.77621 / 49.6 |  |
| 42 | y: infinity, x: 40.341 | 13.93 | air |  |
| 43 | y: infinity, x: 65.604 | 5.84 | 1.62286 / 60.3 |  |
| 44 | y: infinity, x: -68.1 | 7 | air |  |
| 45 | -24.454 | 1.5 | 1.80642 / 35.0 |  |
| 46 | 68.213 | 6.48 | 1.48915 / 70.2 |  |
| 47 | -44.146 | 0.2 | air |  |
| 48 | -4171.602 | 7.52 | 1.62286 / 60.3 |  |
| 49 | -29.849 | 0.2 | air |  |
| 50 | 42.035 | 5.28 | 1.62286 / 60.3 |  |
| 51 | -10000 | 4 | air |  |
| 52 | infinity | 33 | 1.61170 / 46.4 |  |
| 53 | infinity | 13.2 | 1.51825 / 64.2 |  |
| 54 | infinity | 4.027132 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy_1 | focal length in y | position 1 | 12.885 | mm | 0.0515 | printed | below the table |
| fy_2 | focal length in y | position 2 | 49.351 | mm | 0.197 | printed | below the table |
| fy_3 | focal length in y | position 3 | 189.03 | mm | 0.756 | printed | below the table |
| fx_1 | focal length in x | position 1 | 9.76 | mm | 0.039 | printed | below the table |
| fx_2 | focal length in x | position 2 | 37.379 | mm | 0.1495 | printed | below the table |
| fx_3 | focal length in x | position 3 | 143.173 | mm | 0.5727 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first 33 surfaces are the zoom lens. The patent prints them again in each of its six tables.
  Where the copies differ, the number that gives the printed focal lengths at all three positions
  was taken: radius of surface 6 51.797 (table 1 prints 51.197), surface 7 97.915 (tables 3 and 5
  print 91.915), surface 9 17.601 (tables 2 to 6 print -17.601).
- The patent traces the lens for an object at 2.5 m, but the printed focal lengths and the steady
  image place belong to a far object.
- F-number and half field are those of the y direction. In x they are 1.94 to 2.2 and 29.4 to 2.2
  degrees. Those of the middle position are not printed. The program tested the y direction; the
  focal lengths in x and the same image place in both directions were tested too.
- The table was read by an AI from the text of the patent and traced before it was taken.
