# Projection lens for a television tube, 163 mm, F/1.1, two distances

- lens: US6008950A/embodiment-2
- source: US6008950A
- example: Embodiment 2 (Table 2), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 163
- f_number: 1.1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Matsushita (Panasonic). It stays sharp from
10 to 40 times magnification, because two groups move by different amounts when it is focused on a
nearer or farther screen. The aspheric plastic surfaces also have odd powers of the height, which is
rare. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d10 | d12 |
|---|---|---|---|
| 1 | 2605.95 | 18 | 59.94 |
| 2 | 1850.27 | 19.13 | 63.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.104 | 19.9 | 1.49178 / 57.2 | asphere |
| 2 | 616.938 | 45.6 | air | asphere |
| 3 | -959.556 | 8 | 1.75520 / 27.5 |  |
| 4 | 158.213 | 5.7 | air |  |
| 5 | 202.056 | 31 | 1.70000 / 48.0 |  |
| 6 | -278.281 | 1 | air |  |
| 7 | 151.729 | 31 | 1.70000 / 48.0 |  |
| 8 | -341.064 | 20 | air |  |
| 9 | -3303.685 | 7 | 1.75520 / 27.5 |  |
| 10 | 177.84 | d10 | air |  |
| 11 | -786.972 | 14 | 1.49178 / 57.2 | asphere |
| 12 | -149.95 | d12 | air | asphere |
| 13 | -78.399 | 6 | 1.49178 / 57.2 | asphere |
| 14 | -120 | 12 | 1.43500 / 50.7 | cooling liquid |
| 15 | infinity | 10.3 | 1.54040 / 50.7 | front plate of the tube |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.26587E-06 | -5.41648E-07 | 7.57695E-09 | -6.14213E-11 | -7.52283E-13 | 7.31778E-15 | -9.33172E-20 |
| 2 | 0 | -2.17241E-06 | -5.81958E-08 | 2.82413E-11 | -1.47632E-11 | -3.44057E-13 | 2.81976E-15 | 6.85815E-21 |
| 11 | 0 | -1.33623E-05 | 4.4585E-07 | -2.35749E-09 | -6.83115E-11 | -5.16823E-12 | 1.73515E-13 | -1.12704E-17 |
| 12 | 0 | 1.24308E-05 | -6.30842E-07 | 2.68811E-08 | -5.37823E-10 | 5.31444E-12 | 9.38806E-15 | 6.51266E-18 |
| 13 | 0 | 0 | 1.28842E-07 | 0 | 1.47744E-10 | 0 | -4.06661E-14 | 5.70312E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 163 | mm | 0.6 | printed | text, one value for the lens |
| magnification_1 | magnification, image on the tube | position 1 | -0.068 |  | 0.0003 | printed | Table 2 |
| magnification_2 | magnification, image on the tube | position 2 | -0.097 |  | 0.0003 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed magnification
  of each position.
- Surface 12: the patent prints a10 = -6.51266E-18. With the plus sign the path difference on the
  axis falls from over 450 to about 4 and 14 wavelengths, so the sign is a misprint.
- At the second distance the calculated focal length is 159.9 mm; the patent gives one value only.
- The paraxial image lies 2 mm behind the tube face because of the strong aspheres; most of the
  light meets within 0.3 mm of the face.
- The table was read by an AI from the text of the patent and traced before it was taken.
