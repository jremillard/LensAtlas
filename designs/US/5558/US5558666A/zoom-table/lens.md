# Zoom beam expander for a skin laser, spot 1 to 5 mm

- lens: US5558666A/zoom-table
- source: US5558666A
- example: Table of the zoom positions, in text.md
- type: laser beam expander
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 18
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

The handpiece of a carbon dioxide laser for treating skin. Two moving lenses change the width of the
spot, and the beam is so parallel that the distance to the skin hardly matters. By Coherent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 10.6 um, as printed.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Field: not given in the text.
- Image plane: the working plane 200 mm behind surface 1, the last thickness.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 19.961 | 38.316 | 133.723 |
| 2 | 15.542 | 42.238 | 134.22 |
| 3 | 14.241 | 43.463 | 134.296 |
| 4 | 15.714 | 41.426 | 134.86 |
| 5 | 17.49 | 39.428 | 135.082 |
| 6 | 19.961 | 37.055 | 134.984 |
| 7 | 22.585 | 34.969 | 134.446 |
| 8 | 25.324 | 33.151 | 133.525 |
| 9 | 28.183 | 31.529 | 132.288 |
| 10 | 31.168 | 30.072 | 130.76 |
| 11 | 34.284 | 28.758 | 128.958 |
| 12 | 37.538 | 27.565 | 126.897 |
| 13 | 40.934 | 26.48 | 124.586 |
| 14 | 44.48 | 25.488 | 122.032 |
| 15 | 48.181 | 24.581 | 119.238 |
| 16 | 52.045 | 23.746 | 116.209 |
| 17 | 56.08 | 22.977 | 112.943 |
| 18 | 60.291 | 22.267 | 109.442 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 2.4028 | zinc selenide |
| 2 | 55.73 | d2 | air |  |
| 3 | 39.9 | 4 | 2.4028 | zinc selenide |
| 4 | infinity | d4 | air |  |
| 5 | -22.2 | 2 | 2.4028 | zinc selenide |
| 6 | infinity | d6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| spot_6 | width of the laser spot 200 mm behind surface 1 | position 6, Gaussian beam with its waist of 5 mm at surface 1 | 2.1183 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_8 | width of the laser spot 200 mm behind surface 1 | position 8, Gaussian beam with its waist of 5 mm at surface 1 | 2.5398 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_10 | width of the laser spot 200 mm behind surface 1 | position 10, Gaussian beam with its waist of 5 mm at surface 1 | 2.9486 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_12 | width of the laser spot 200 mm behind surface 1 | position 12, Gaussian beam with its waist of 5 mm at surface 1 | 3.3965 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_14 | width of the laser spot 200 mm behind surface 1 | position 14, Gaussian beam with its waist of 5 mm at surface 1 | 3.8876 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_16 | width of the laser spot 200 mm behind surface 1 | position 16, Gaussian beam with its waist of 5 mm at surface 1 | 4.4245 | mm | 0.03 | printed | table of the zoom positions (SS) |
| spot_18 | width of the laser spot 200 mm behind surface 1 | position 18, Gaussian beam with its waist of 5 mm at surface 1 | 5.0102 | mm | 0.03 | printed | table of the zoom positions (SS) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the places P1 of surface 3 and P2 of surface 6, measured from surface 1. The
  spaces here are calculated from them.
- The width of the entering beam is not printed. With 5 mm (the wave optics of a Gaussian beam with
  its waist at surface 1) all 18 printed spot widths come out: within 0.5 % from position 6 on,
  within 4 % for the smallest spots.
- The patent adds weak diffractive structures to surfaces 1 and 4 for the red aiming laser and gives
  no numbers for them. They are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
