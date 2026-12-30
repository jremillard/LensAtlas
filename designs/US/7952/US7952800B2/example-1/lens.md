# Zoom relay lens of a microscope, magnification 1.5 to 0.857, example 1

- lens: US7952800B2/example-1
- source: US7952800B2
- example: Example 1, Table 1, in text.md
- type: microscope relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1.5 to -0.857
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens with variable magnification by Nikon Corporation, from the patent "Variable power relay
optical system and microscope equipped therewith". It pictures the first image of the objective on
the plane of the eyepiece or camera. The pupil of the objective is pictured on a plane outside the
moving lenses that does not move, so that a phase plate can stand there for phase contrast at every
magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.03
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | d3 | d6 | d9 | d12 |
|---|---|---|---|---|---|
| 1 | -1.5 | 1 | 24.29 | 14.82 | 127.47 |
| 2 | -1 | 47.03 | 19.16 | 1 | 100.39 |
| 3 | -0.857 | 63.09 | 16.63 | 7.61 | 80.26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.4525 | 4 | 1.7859000 / 44.18 |  |
| 2 | -29.1136 | 3 | 1.8038400 / 33.89 |  |
| 3 | -29.9569 | d3 | air |  |
| 4 | -43.5707 | 3 | 1.7552000 / 27.51 |  |
| 5 | -22.0222 | 2 | 1.7668400 / 46.79 |  |
| 6 | 102.9406 | d6 | air |  |
| 7 | -601.8816 | 5 | 1.7880000 / 47.38 |  |
| 8 | -31.7644 | 2 | 1.7173600 / 28.55 |  |
| 9 | -67.5321 | d9 | air |  |
| 10 | 243.9681 | 5 | 1.7880000 / 47.38 |  |
| 11 | -43.8524 | 2 | 1.7950400 / 28.55 |  |
| 12 | -175.6264 | d12 | air |  |
| 13 | infinity | 61.8 | air | stop, pupil |
| 14 | 71.445 | 5.8 | 1.5168000 / 64.10 |  |
| 15 | -52.461 | 3 | 1.6476900 / 33.88 |  |
| 16 | -176.758 | 115.82 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1 | -1.5 |  | 0.006 | printed | Table 1 |
| magnification_2 | lateral magnification | position 2 | -1 |  | 0.004 | printed | Table 1 |
| magnification_3 | lateral magnification | position 3 | -0.857 |  | 0.00343 | printed | Table 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 115.82 | mm | 0.6 | printed | Table 1 |
| bf_2 | paraxial image distance from the last surface | position 2 | 115.82 | mm | 0.6 | printed | Table 1 |
| bf_3 | paraxial image distance from the last surface | position 3 | 115.82 | mm | 0.6 | printed | Table 1 |
| pupil_1 | distance from the object to the pupil, all spaces added | position 1 | 213.58 | mm | 0.05 | printed | Table 1, "I1 to P" |
| pupil_2 | distance from the object to the pupil, all spaces added | position 2 | 213.58 | mm | 0.05 | printed | Table 1, "I1 to P" |
| pupil_3 | distance from the object to the pupil, all spaces added | position 3 | 213.58 | mm | 0.05 | printed | Table 1, "I1 to P" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the first image of the microscope, 20 mm in front of surface 1.
- Surface 13 is the pupil plane, where the patent places the phase plate. The light comes from the
  object with its middle rays parallel to the axis (telecentric).
- The text gives 0.05 as an example of the aperture of the light behind the ring of a phase contrast
  illumination.
- The table was read by an AI from the text of the patent and traced before it was taken.
