# Relay lens at natural size, NA 0.32, for deep red light

- lens: US5886835A/table-1
- source: US5886835A
- example: Table 1, in text.md
- type: relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.710, 0.680, 0.740
- reading: AI

## Description

A symmetric lens that copies a small picture at natural size with a high aperture, from one light
valve to another in a projector. By Nikon and Victor Company of Japan (JVC).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 710 nm. The values for 680 and 740 nm are in the remarks.

## System

- Object at a distance of 1.01 from surface 1.
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.7 | 1.512797 | index 1.513612 at 680 nm, 1.512059 at 740 nm |
| 2 | infinity | 3.3 | air |  |
| 3 | -500.24596 | 4 | 1.790930 | index 1.793681 at 680 nm, 1.788511 at 740 nm |
| 4 | 77.32817 | 18.5 | air |  |
| 5 | -294.33699 | 12 | 1.728609 | index 1.730960 at 680 nm, 1.726541 at 740 nm |
| 6 | -87.59558 | 31.2 | air |  |
| 7 | -354.84245 | 21 | 1.706538 | index 1.707841 at 680 nm, 1.705364 at 740 nm |
| 8 | -78.9094 | 0.3 | air |  |
| 9 | 82.10719 | 20 | 1.706538 | index 1.707841 at 680 nm, 1.705364 at 740 nm |
| 10 | -734.20847 | 0.3 | air |  |
| 11 | 57.23681 | 18 | 1.584404 | index 1.585357 at 680 nm, 1.583545 at 740 nm |
| 12 | -186.621 | 4 | 1.790930 | index 1.793681 at 680 nm, 1.788511 at 740 nm |
| 13 | 37.52125 | 13.7 | air |  |
| 14 | infinity | 13.7 | air | aperture stop |
| 15 | -37.52125 | 4 | 1.790930 | index 1.793681 at 680 nm, 1.788511 at 740 nm |
| 16 | 186.621 | 18 | 1.584404 | index 1.585357 at 680 nm, 1.583545 at 740 nm |
| 17 | -57.23681 | 0.3 | air |  |
| 18 | 734.20847 | 20 | 1.706538 | index 1.707841 at 680 nm, 1.705364 at 740 nm |
| 19 | -82.10719 | 0.3 | air |  |
| 20 | 78.9094 | 21 | 1.706538 | index 1.707841 at 680 nm, 1.705364 at 740 nm |
| 21 | 354.84245 | 31.2 | air |  |
| 22 | 87.59558 | 12 | 1.728609 | index 1.730960 at 680 nm, 1.726541 at 740 nm |
| 23 | 294.33699 | 18.5 | air |  |
| 24 | -77.32817 | 4 | 1.790930 | index 1.793681 at 680 nm, 1.788511 at 740 nm |
| 25 | 500.24596 | 3.3 | air |  |
| 26 | infinity | 12.7 | 1.512797 | index 1.513612 at 680 nm, 1.512059 at 740 nm |
| 27 | infinity | 1.01 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.72 | mm | 0.1 | printed | Table 1 |
| magnification | magnification |  | -1 |  | 0.003 | printed | Table 1 |
| bf | distance from the last surface to the image |  | 1.01 | mm | 0.02 | printed | Table 1 (D0) |
| total_length | distance from object to image |  | 320.02 | mm | 0.02 | printed | Table 1 (OWD) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat glasses at both ends are the cover glasses. No Abbe numbers are printed, only the index
  at three wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
