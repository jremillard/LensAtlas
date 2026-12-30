# Laser collimator, aspheric and flat, F/1.7

- lens: US5371632A/embodiment-3
- source: US5371632A
- example: Embodiment 3
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0
- f_number: 1.7
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens that makes the light of a laser diode parallel. One face is aspheric, the other
flat, so small errors when it is put together do little harm. The flat window of the laser is part
of the table. The parallel light comes first here, so the laser is on the right. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints ξ = 1 + K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.69076 | 3.5 | 1.73815 | asphere |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 0.25 | 1.51118 | window of the laser |
| 4 | infinity | 1.820945 | air |  |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.3166247E-03 | -1.0317051E-04 | -2.3732924E-07 | -3.9380806E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric table prints ξ = 0.1, with the power of ten missing. Only ξ = 1 (a sphere as the
  base) gives a sharp focus: 0.006 waves in embodiment 1 instead of 2.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
