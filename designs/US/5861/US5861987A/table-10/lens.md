# Relay lens for stereo endoscopes, NA 0.142, second form

- lens: US5861987A/table-10
- source: US5861987A
- example: Table 10, second relay lens of FIG. 14, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.142
- wavelength_um: 0.5876
- reading: AI

## Description

One relay lens for the tube of a stereo endoscope, by Olympus. It hands a picture on at its natural
size. Several of them stand in a row. It is made of long glass rods, so that little light is lost.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.142.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1895 | 43.7 | 1.62004 / 36.25 |  |
| 2 | -834.4062 | 2 | air |  |
| 3 | 32.2884 | 1.57 | 1.8061 / 40.95 |  |
| 4 | 14.563 | 3.93 | 1.60311 / 60.7 |  |
| 5 | -34.7147 | 1.3 | air |  |
| 6 | infinity | 1.3 | air | stop |
| 7 | 34.7147 | 3.93 | 1.60311 / 60.7 |  |
| 8 | -14.563 | 1.57 | 1.8061 / 40.95 |  |
| 9 | -32.2884 | 2 | air |  |
| 10 | 834.4062 | 43.7 | 1.62004 / 36.25 |  |
| 11 | -21.1895 | 4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text, relay in natural size |
| image | image distance from the last surface |  | 4 | mm | 0.01 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the plane of symmetry, given in the table as its own surface.
- Length from picture to picture 113 mm; printed is focal length divided by length 0.274.
- The table was read by an AI from the text of the patent and traced before it was taken.
