# Achromatic disc lens, cemented, NA 0.55

- lens: US5467225A/embodiment-2
- source: US5467225A
- example: Embodiment 2
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0
- numerical_aperture: 0.55
- wavelength_um: 0.83
- reading: AI

## Description

A cemented pair of lenses for optical disc drives. Its two outer faces are aspheric. The focus
hardly moves when the wavelength of the laser jumps, which happens between reading and writing. The
light goes through the disc, which is part of the table. From Nikon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 830 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.02113 | 2.7 | 1.56283 | asphere |
| 2 | -3 | 1.5 | 1.7935 | cemented |
| 3 | -3.87661 | 1.5 | air | working distance, asphere |
| 4 | infinity | 1.2 | 1.57 | disc |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1315 | -3.01134E-03 | -2.59374E-04 | -1.95375E-05 | -3.97403E-06 |
| 3 | -0.007 | 1.14044E-02 | -2.39372E-03 | 4.03264E-04 | -3.02845E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints index / Abbe number at the d line: 1.56907 / 71.3 and 1.81786 / 23.7. The values
  at the laser wavelength of 830 nm are not printed. They are calculated from the dispersion; with
  them the focal length and the focus in the disc come out as printed.
- The index of the disc (polycarbonate) is not printed. 1.57 is used.
- The patent prints the two columns of aspheric terms the wrong way round. As printed the light can
  not get through the lens; exchanged, the path difference is below 0.01 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
