# Relay lens and phone camera lens of a smartphone microscope

- lens: US11378792B2/tables-3-and-4
- source: US11378792B2
- example: Numerical data 3 and 4, Tables 3 and 4, in text.md
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The second half of a small microscope by MIL-KIN Inc. that uses the camera of a smartphone: a lens
group in the microscope makes the light of the first image nearly parallel, and the camera lens of
the phone, given here as an example with three lenses, makes the image on the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5.89 from surface 1.
- Stop: not given. Use surface 8. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.05
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.298 | 5 | 1.51633 / 64.1 |  |
| 2 | -6.717 | 2 | 1.84666 / 23.8 |  |
| 3 | -11.402 | 0.2 | air |  |
| 4 | 9.785 | 3 | 1.51633 / 64.1 |  |
| 5 | infinity | 3 | air |  |
| 6 | infinity | 0.5 | 1.52308 / 58.6 | cover glass |
| 7 | infinity | 0 | air | cover glass, rear face |
| 8 | 3.565 | 1.2 | 1.62041 / 60.3 |  |
| 9 | -17.768 | 1 | air |  |
| 10 | -2.186 | 0.6 | 1.62004 / 36.4 |  |
| 11 | 4.617 | 0.8 | air |  |
| 12 | -65.01 | 1.5 | 1.62041 / 60.3 |  |
| 13 | -2.456 | 6.6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 6.6 | mm | 0.03 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no space between the cover glass of the microscope (surface 7) and the lens of
  the phone. Without a space the image lies at the printed distance of 6.6, so none is taken.
- For focusing the lens of the phone moves.
- The table was read by an AI from the text of the patent and traced before it was taken.
