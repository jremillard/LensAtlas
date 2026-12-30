# Infrared zoom lens around a visible zoom lens, 21 to 60 mm

- lens: US6870690B1/table-2a
- source: US6870690B1
- example: Tables 2A, 3 and 4A, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, conic, even asphere, diffractive
- materials: refractive index
- configurations: 4
- object: finite
- focal_length_mm: 21.0 to 59.5
- wavelength_um: 10.0
- reading: AI

## Description

The infrared half of a zoom lens for two kinds of light. A zoom lens for visible light sits in the
middle and is moved together with it. Three positions are zoom settings for a far object, the fourth
is for an object at 600 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive terms C2, C4, C6 are the light path in mm that the grooves add: C2 y² + C4 y⁴ + C6
  y⁶, with y in mm. A negative C2 focuses. The refraction-only focal length of this table is
  therefore different.
- Printed as phase in radians at the printed radius: -47.916994 at 26 mm, 39.46 at 15 mm, -34.195207
  at 21 mm, -30.9673 at 18.5 mm. Changed to mm of path at 10 µm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d3 | d5 | d7 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 1 | 1.893045 | 17.95646 | 8.95193 | 25 | 15.37 |
| 2 | infinity | 1 | 12.15629 | 11.89784 | 4.74731 | 42 | 8.93 |
| 3 | infinity | 1 | 17.84855 | 2 | 8.95289 | 50 | 5.237 |
| 4 | 600 | 4.592189 | 17.84855 | 2 | 8.95289 | 50 | 5.237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.68131 | 6 | 2.6431 | AMTIR4, asphere |
| 2 | 2847.093 | d2 | air | asphere |
| 3 | infinity | d3 | air | plane without glass |
| 4 | -46.08211 | 2.4 | 2.6431 | AMTIR4, asphere |
| 5 | 53.02568 | d5 | air | asphere |
| 6 | 45.52305 | 5 | 2.6431 | AMTIR4, asphere |
| 7 | 214.604 | d7 | air | asphere |
| 8 | infinity | 19.3061 | air | stop of settings 1 and 2 |
| 9 | 50.59115 | 4 | 2.6431 | AMTIR4, asphere |
| 10 | 669.0731 | 25.14 | air | asphere |
| 11 | infinity | 1 | 4.0038 | germanium |
| 12 | infinity | 0.5 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 1.081439 | 0 | 0 |
| 2 | 0 | 8.6438078E-07 | -1.1018959E-10 |
| 4 | -6.43137 | 0 | 0 |
| 5 | -1.562856 | -2.0200256E-06 | 6.5985686E-10 |
| 6 | -4.07756 | 0 | 0 |
| 7 | -2.800258 | -2.0632414E-06 | 1.8567942E-09 |
| 9 | -1.510571 | -7.3770432E-06 | -1.3774416E-08 |
| 10 | 0 | -7.4626349E-06 | -8.4132712E-09 |

Diffractive terms, in mm of light path at 10 µm:

| surface | C2 |
|---|---|
| 2 | -0.00011281400078705162 |
| 5 | 0.00027912240241805285 |
| 7 | -0.0001234089846734826 |
| 10 | -0.00014400581064162604 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | distance from the detector window to the detector | position 1 | 0.5 | mm | 0.1 | printed | Table 2A, in text.md |
| bf_2 | distance from the detector window to the detector | position 2 | 0.5 | mm | 0.1 | printed | Table 2A, in text.md |
| bf_3 | distance from the detector window to the detector | position 3 | 0.5 | mm | 0.1 | printed | Table 2A, in text.md |
| bf_4 | distance from the detector window to the detector | position 4 | 0.5 | mm | 0.1 | printed | Table 2A, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In positions 3 and 4 the patent has the stop at surface 1.
- The focal length was calculated for a far object: 21.01, 35.12, 59.52, 70.23 mm. The light on the
  axis comes together +0.033, +0.036, -0.035, +0.034 mm from the detector.
- The space d7 follows from the line "Thi So P2 7 36.20144" of Table 4A: surface 8 stays 36.20144 mm
  behind surface 3. In position 1 this gives 8.952 mm, the number of Table 2A.
- The table was read by an AI from the text of the patent and traced before it was taken.
