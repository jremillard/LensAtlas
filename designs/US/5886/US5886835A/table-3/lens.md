# Relay lens at natural size, NA 0.32, for deep red light

- lens: US5886835A/table-3
- source: US5886835A
- example: Table 3, in text.md
- type: relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.32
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

- Object at a distance of 1.02 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.32.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.7 | 1.512802 | index 1.513615 at 680 nm, 1.512066 at 740 nm |
| 2 | infinity | 2 | air |  |
| 3 | 3588.457 | 5 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 4 | 69.81578 | 12.8 | air |  |
| 5 | -173.60419 | 11 | 1.745850 | index 1.748013 at 680 nm, 1.743937 at 740 nm |
| 6 | -87.04525 | 44.5 | air |  |
| 7 | -1934.1848 | 19 | 1.690665 | index 1.691901 at 680 nm, 1.689552 at 740 nm |
| 8 | -88.92216 | 0.2 | air |  |
| 9 | 100.55292 | 18 | 1.690665 | index 1.691901 at 680 nm, 1.689552 at 740 nm |
| 10 | -329.89164 | 0.2 | air |  |
| 11 | 57.58631 | 16 | 1.584386 | index 1.585345 at 680 nm, 1.583521 at 740 nm |
| 12 | 331.54986 | 1.5 | air |  |
| 13 | 1345.026 | 4 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 14 | 40.76241 | 12.1 | air |  |
| 15 | infinity | 12.1 | air | aperture stop |
| 16 | -40.76241 | 4 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 17 | -1345.026 | 1.5 | air |  |
| 18 | -331.54986 | 16 | 1.584386 | index 1.585345 at 680 nm, 1.583521 at 740 nm |
| 19 | -57.58631 | 0.2 | air |  |
| 20 | 329.89164 | 18 | 1.690665 | index 1.691901 at 680 nm, 1.689552 at 740 nm |
| 21 | -100.55292 | 0.2 | air |  |
| 22 | 88.92216 | 19 | 1.690665 | index 1.691901 at 680 nm, 1.689552 at 740 nm |
| 23 | 1934.1848 | 44.5 | air |  |
| 24 | 87.04525 | 11 | 1.745850 | index 1.748013 at 680 nm, 1.743937 at 740 nm |
| 25 | 173.60419 | 12.8 | air |  |
| 26 | -69.81578 | 5 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 27 | -3588.457 | 2 | air |  |
| 28 | infinity | 12.7 | 1.512802 | index 1.513615 at 680 nm, 1.512066 at 740 nm |
| 29 | infinity | 1.02 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.86 | mm | 0.1 | printed | Table 3 |
| magnification | magnification |  | -1 |  | 0.003 | printed | Table 3 |
| bf | distance from the last surface to the image |  | 1.02 | mm | 0.02 | printed | Table 3 (D0) |
| total_length | distance from object to image |  | 320.04 | mm | 0.02 | printed | Table 3 (OWD) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat glasses at both ends are the cover glasses. No Abbe numbers are printed, only the index
  at three wavelengths.
- The text prints 136.00 for the thickness of surface 76 of the patent (18 here). The mirrored
  half has 16.00.
- The table prints the radius of surface 7 here (66 in the patent) as 1934.18480, without its minus
  sign. The claims print -1934.18480, and the mirrored surface 23 (81 in the patent) is 1934.18480.
  With this the focal length, the magnification and the image distance come out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
