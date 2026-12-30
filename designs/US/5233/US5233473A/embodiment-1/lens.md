# Rigid endoscope, objective and five relay lenses, field 60 degrees

- lens: US5233473A/embodiment-1
- source: US5233473A
- example: Embodiment 1, in text.md
- type: endoscope
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The whole optical train of a rigid endoscope up to the image in front of the eyepiece. An aspheric
surface in the objective takes away part of the barrel distortion. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2568 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1712 | air |  |
| 3 | infinity | 0.1712 | 1.78800 / 47.43 |  |
| 4 | 1.517 | 0.2568 | air |  |
| 5 | infinity | 0.6218 | 1.78800 / 47.43 |  |
| 6 | infinity | 2.2464 | 1.78800 / 47.43 |  |
| 7 | 318.5083 | 0.2568 | air |  |
| 8 | 2.6974 | 1.661 | 1.64000 / 60.09 |  |
| 9 | -1.4555 | 0.4281 | 1.84666 / 23.88 |  |
| 10 | -2.1319 | 0.0856 | air | asphere |
| 11 | 5.6192 | 0.4281 | 1.72825 / 28.46 |  |
| 12 | 2.4376 | 1.7038 | 1.77250 / 49.66 |  |
| 13 | 5.8926 | 3.4247 | air |  |
| 14 | 9.7389 | 20.5479 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.4469 | air |  |
| 16 | 13.2329 | 2.2688 | 1.65160 / 58.67 |  |
| 17 | -2.9897 | 1.1558 | 1.80610 / 40.95 |  |
| 18 | -6.6781 | 2.4058 | air |  |
| 19 | infinity | 20.5479 | 1.62004 / 36.25 |  |
| 20 | -9.7389 | 3.4247 | air |  |
| 21 | 9.7389 | 20.5479 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.4469 | air |  |
| 23 | 13.2329 | 2.2688 | 1.65160 / 58.67 |  |
| 24 | -2.9897 | 1.1558 | 1.80610 / 40.95 |  |
| 25 | -6.6781 | 2.4058 | air |  |
| 26 | infinity | 20.5479 | 1.62004 / 36.25 |  |
| 27 | -9.7389 | 3.4247 | air |  |
| 28 | 9.7389 | 20.5479 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.4469 | air |  |
| 30 | 13.2329 | 2.2688 | 1.65160 / 58.67 |  |
| 31 | -2.9897 | 1.1558 | 1.80610 / 40.95 |  |
| 32 | -6.6781 | 2.4058 | air |  |
| 33 | infinity | 20.5479 | 1.62004 / 36.25 |  |
| 34 | -9.7389 | 3.4247 | air |  |
| 35 | 9.7389 | 20.5479 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.4469 | air |  |
| 37 | 13.2329 | 2.2688 | 1.65160 / 58.67 |  |
| 38 | -2.9897 | 1.1558 | 1.80610 / 40.95 |  |
| 39 | -6.6781 | 2.4058 | air |  |
| 40 | infinity | 20.5479 | 1.62004 / 36.25 |  |
| 41 | -9.7389 | 3.4247 | air |  |
| 42 | 9.7389 | 20.5479 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.4469 | air |  |
| 44 | 13.2329 | 2.2688 | 1.65160 / 58.67 |  |
| 45 | -2.9897 | 1.1558 | 1.80610 / 40.95 |  |
| 46 | -6.6781 | 2.4058 | air |  |
| 47 | infinity | 18.5616 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.8579 | 1.51633 / 64.15 |  |
| 49 | -21.6036 | 1.705722 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.98E-02 | 1.1706E-07 | 1.481E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 1.492 | mm | 0.005968 | printed | Embodiment 1 |
| image_height | image height | half field 30 degrees, without its sign | 0.839 | mm | 0.0084 | printed | Embodiment 1 |
| distortion | distortion | half field 30 degrees | -2 | % | 1.5 | printed | Embodiment 1 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- Two spaces of the objective are misprinted: d_4 = 0.24568 stands for 0.2568 (as d_1 and d_7) and
  d_10 = 0.856 for 0.0856. With both the focal length is the printed 1.492.
- The relay lenses repeat every seven surfaces, and so do the printed numbers, but for slips in
  surfaces 20, 21, 25, 41. There the value of the other relays is used.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
