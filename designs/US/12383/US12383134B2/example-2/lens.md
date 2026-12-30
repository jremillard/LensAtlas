# Pupil relay for a fundus scanner, 13 elements

- lens: US12383134B2/example-2
- source: US12383134B2
- example: Example 2, in text.md
- type: ophthalmic lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4762
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nikon from a patent on ophthalmic devices that scan the fundus of the eye. It images
the pupil of the scanner into the pupil of the eye. It has 13 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.12349 | 6.632 | 1.7859 / 44.17 | element 1 |
| 2 | 62.11636 | 10.184 | air |  |
| 3 | -335.629 | 5 | 1.84666 / 23.8 | element 2 |
| 4 | 35.49029 | 6.949 | air |  |
| 5 | -69.3516 | 10.485 | 1.755 / 52.34 | element 3 |
| 6 | -27.9288 | 0.5 | air |  |
| 7 | 204.6868 | 5 | 1.69895 / 30.13 | element 4 |
| 8 | 31.00309 | 23.471 | 1.755 / 52.34 | element 5 |
| 9 | -74.2074 | 30 | air |  |
| 10 | infinity | 54.116 | air | plane without effect |
| 11 | 46.2911 | 16.902 | 1.755 / 52.34 | element 6 |
| 12 | -32.6508 | 5 | 1.84666 / 23.8 | element 7 |
| 13 | -364.222 | 26.645 | air |  |
| 14 | 11.66935 | 7.439 | 1.85026 / 32.35 | element 8 |
| 15 | 7.539325 | 4.349 | air |  |
| 16 | -14.4018 | 16.764 | 1.64 / 60.19 | element 9 |
| 17 | -15.1784 | 166.985 | air |  |
| 18 | infinity | 46.561 | air | plane without effect |
| 19 | 245.4849 | 28.161 | 1.62041 / 60.25 | element 10 |
| 20 | -191.188 | 0.5 | air |  |
| 21 | 84.21076 | 50.485 | 1.62041 / 60.25 | element 11 |
| 22 | -113.415 | 5 | 1.84666 / 23.8 | element 12 |
| 23 | 447.2304 | 0.5 | air |  |
| 24 | 40.128 | 27.364 | 1.754998 / 52.32 | element 13 |
| 25 | 61.01281 | 25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 25 | mm | 1.2 | printed | lens table of Example 2 in text.md |
| m | magnification of the pupil, 1/2.1 |  | 0.4762 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the scanning pupil as surface 1, so the numbers here are one lower.
- The system has no power as a whole: parallel light from the scanner reaches the eye as parallel
  light, turned about the pupil. The lens is given here as the relay from the scanning pupil to the
  pupil of the eye, which the table allows to check.
- The table was read by an AI from the text of the patent and traced before it was taken.
