# Stereo endoscope that splits the light behind the relay lenses, first embodiment

- lens: US5861987A/table-3-1
- source: US5861987A
- example: Table 3-1, first embodiment, in text.md
- type: endoscope
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.14661
- wavelength_um: 0.5876
- reading: AI

## Description

The lenses in the tube of a stereo endoscope for surgery, by Olympus. One wide-angle lens makes a
picture, and relay lenses of long glass rods carry it through the tube. The two pictures for the
left and right eye are parted only behind the tube, by a stop with two holes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.004.
- Field: object heights up to 25.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 0.8 | 1.78472 / 25.76 |  |
| 4 | 5 | 1.4 | air |  |
| 5 | infinity | 21.57 | 1.883 / 40.78 |  |
| 6 | infinity | 5.6 | 1.883 / 40.78 | stop |
| 7 | -8.314 | 1.1 | air |  |
| 8 | -6.259 | 1 | 1.57501 / 41.49 |  |
| 9 | 9.438 | 3.5 | 1.883 / 40.78 |  |
| 10 | -28.64 | 0.7 | air |  |
| 11 | infinity | 11.5 | 1.883 / 40.78 |  |
| 12 | -14.132 | 1.3 | air |  |
| 13 | -12.955 | 1.7 | 1.80518 / 25.43 |  |
| 14 | 5.883 | 5.3 | 1.48749 / 70.21 |  |
| 15 | -13.34 | 0.3 | air |  |
| 16 | 27.136 | 10.2 | 1.883 / 40.78 |  |
| 17 | -13.798 | 1.2 | 1.80518 / 25.43 |  |
| 18 | -90.667 | 5 | air |  |
| 19 | infinity | 5 | air |  |
| 20 | 18.75 | 34.02 | 1.62004 / 36.25 |  |
| 21 | -7.783 | 1.98 | 1.80518 / 25.43 |  |
| 22 | -24.364 | 0.5 | air |  |
| 23 | 26.158 | 20 | 1.62004 / 36.25 |  |
| 24 | -26.158 | 0.5 | air |  |
| 25 | 24.364 | 1.98 | 1.80518 / 25.43 |  |
| 26 | 7.783 | 34.02 | 1.62004 / 36.25 |  |
| 27 | -18.75 | 10 | air |  |
| 28 | 18.75 | 34.02 | 1.62004 / 36.25 |  |
| 29 | -7.783 | 1.98 | 1.80518 / 25.43 |  |
| 30 | -24.364 | 0.5 | air |  |
| 31 | 26.158 | 20 | 1.62004 / 36.25 |  |
| 32 | -26.258 | 0.5 | air |  |
| 33 | 24.364 | 1.98 | 1.80518 / 25.43 |  |
| 34 | 7.783 | 34.02 | 1.62004 / 36.25 |  |
| 35 | -18.75 | 10 | air |  |
| 36 | 18.75 | 34.02 | 1.62004 / 36.25 |  |
| 37 | -7.783 | 1.98 | 1.80518 / 25.43 |  |
| 38 | -24.364 | 0.5 | air |  |
| 39 | 26.158 | 20 | 1.62004 / 36.25 |  |
| 40 | -26.158 | 0.5 | air |  |
| 41 | 19.375 | 3 | 1.883 / 40.78 |  |
| 42 | infinity | 1.5 | 1.72825 / 28.46 |  |
| 43 | 8.682 | 6.12 | air |  |
| 44 | 12.42 | 3 | 1.7725 / 49.6 |  |
| 45 | 19.072 | 20.78 | air |  |
| 46 | 16.619 | 4 | 1.883 / 40.78 |  |
| 47 | 135.138 | 6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 40 mm | 6 | mm | 0.08 | printed | table 3-1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: 40 mm, printed in Table 2.
- The printed image distance after the first seven lenses is 5.0 mm; the table gives 5.006.
- The lenses behind the picture (Table 3-2) have a stop with two shifted holes and the last distance
  is not printed, so they are left out.
- Field: from the printed full angle of 65.1 degrees.
- Aperture: a choice. The patent gives the numerical aperture inside the relay lenses.
- Stop: the text calls it the entrance pupil, inside the glass block behind the front lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
