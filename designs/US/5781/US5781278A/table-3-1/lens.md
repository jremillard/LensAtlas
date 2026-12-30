# Lithography lens for 365 nm, NA 0.6, embodiment 3

- lens: US5781278A/table-3-1
- source: US5781278A
- example: Table 3-1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and exposure apparatus with the same". Six groups
of lenses, telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 87.583 from surface 1.
- Stop: not given in the text. Use surface 38. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 610.0931 | 13.457 | 1.61298 |  |
| 2 | 276.5205 | 16.093 | air |  |
| 3 | 1636.474 | 26.146 | 1.61536 |  |
| 4 | -268.0358 | 0.902 | air |  |
| 5 | 147.5787 | 27.136 | 1.61536 |  |
| 6 | -2953.579 | 0.903 | air |  |
| 7 | 172.782 | 21.104 | 1.61536 |  |
| 8 | infinity | 2.942 | air |  |
| 9 | -1305.519 | 8.523 | 1.61298 |  |
| 10 | 83.4389 | 15.896 | air |  |
| 11 | 275.7692 | 19.035 | 1.48734 |  |
| 12 | -219.544 | 0.896 | air |  |
| 13 | 3000.03 | 16.702 | 1.61536 |  |
| 14 | 96.8293 | 24.649 | air |  |
| 15 | -118.7918 | 13.921 | 1.61536 |  |
| 16 | 387.2409 | 23.633 | air |  |
| 17 | -86.3493 | 15.076 | 1.61536 |  |
| 18 | 1473.318 | 0.902 | air |  |
| 19 | 1294.431 | 31.438 | 1.48734 |  |
| 20 | -131.0925 | 0.454 | air |  |
| 21 | -287.8875 | 20.745 | 1.61536 |  |
| 22 | -165.2247 | 0.448 | air |  |
| 23 | -1789.386 | 26.477 | 1.61536 |  |
| 24 | -284.3292 | 0.611 | air |  |
| 25 | 409.7504 | 28.843 | 1.61536 |  |
| 26 | -643.5773 | 0.637 | air |  |
| 27 | 180.97 | 34.003 | 1.61536 |  |
| 28 | 1795.217 | 0.626 | air |  |
| 29 | 206.8631 | 21.168 | 1.61536 |  |
| 30 | 123.5155 | 0.629 | air |  |
| 31 | 121.0004 | 19.23 | 1.61298 |  |
| 32 | 104.26 | 34.38 | air |  |
| 33 | -268.7068 | 14.098 | 1.61298 |  |
| 34 | 196.7689 | 26.161 | air |  |
| 35 | -114.8807 | 10.696 | 1.61298 |  |
| 36 | 797.4471 | 0.896 | air |  |
| 37 | 575.0873 | 17.111 | 1.48734 |  |
| 38 | -474.8231 | 19.815 | air |  |
| 39 | -400.0702 | 23.997 | 1.48734 |  |
| 40 | -154.7778 | 0.648 | air |  |
| 41 | 491.6362 | 35.816 | 1.48734 |  |
| 42 | -280.5568 | 0.447 | air |  |
| 43 | 631.9865 | 28.693 | 1.61536 |  |
| 44 | -880.8443 | 25.761 | air |  |
| 45 | -182.5599 | 23.39 | 1.61298 |  |
| 46 | -302.7538 | 0.444 | air |  |
| 47 | 619.3759 | 27.786 | 1.61536 |  |
| 48 | -529.1065 | 0.446 | air |  |
| 49 | 155.8115 | 37.377 | 1.48734 |  |
| 50 | 980.3591 | 0.437 | air |  |
| 51 | 113.0551 | 37.595 | 1.48734 |  |
| 52 | 503.2195 | 4.279 | air |  |
| 53 | 1232.229 | 16.729 | 1.61298 |  |
| 54 | 76.466 | 4.767 | air |  |
| 55 | 87.1127 | 32.907 | 1.48734 |  |
| 56 | -1066.042 | 0.879 | air |  |
| 57 | 520.6122 | 14.917 | 1.61298 |  |
| 58 | 84.7557 | 0.885 | air |  |
| 59 | 62.7355 | 23.713 | 1.48734 |  |
| 60 | 269.7017 | 14.121 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 38 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: 26.7 mm is the diameter on the wafer. The height is half of it.
- With NA 0.6 the path difference on the axis is 0.028 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
