# Objective lens for CD used for DVD with a glass plate, NA 0.6, f 3.4 mm

- lens: US5889749A/dvd-with-plate
- source: US5889749A
- example: Tables 3(D) and 4 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- numerical_aperture: 0.6
- wavelength_um: 0.635
- reading: AI

## Description

The objective for the thick disc, with a flat glass plate of 0.607 mm added, so that it is also
sharp in a disc with a thin cover layer (0.6 mm).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 635 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.08.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.10068066 | 2.6 | 1.49005 | objective, asphere |
| 2 | -4.77632074 | 1.23549 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | 0.607 | 1.51454 | compensating plate |
| 5 | infinity | -4.9e-06 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.8396195874 | 4.492574964E-03 | 3.319091738E-04 | -1.184990409E-05 | 7.854516049E-06 |
| 2 | -17.69604076 | 7.257121809E-03 | -1.813253567E-03 | 4.390975137E-04 | -4.948854368E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The K of the patent (0.1603804126 and -16.69604076) is 1 more than the usual conic constant, as in
  other patents of Fuji: with the usual meaning the wave error is hundreds of waves, with 1 less it
  is 0.002 waves.
- The table puts the plate behind the disc. In use it stands between lens and disc (or before the
  lens); for the light the order makes no difference.
- The distance from the lens to the disc puts the focus at the back of the last plate.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
