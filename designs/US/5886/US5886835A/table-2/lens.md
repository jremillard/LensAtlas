# Relay lens at natural size, NA 0.32, for deep red light

- lens: US5886835A/table-2
- source: US5886835A
- example: Table 2, in text.md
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

- Object at a distance of 0.99 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.32.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.7 | 1.512802 | index 1.513615 at 680 nm, 1.512066 at 740 nm |
| 2 | infinity | 2 | air |  |
| 3 | -684.98492 | 5 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 4 | 90.83981 | 19.9 | air |  |
| 5 | -155.98445 | 12 | 1.739564 | index 1.741513 at 680 nm, 1.737835 at 740 nm |
| 6 | -81.13535 | 26.4 | air |  |
| 7 | -291.02215 | 22 | 1.765243 | index 1.766750 at 680 nm, 1.763894 at 740 nm |
| 8 | -78.87721 | 0.5 | air |  |
| 9 | 80.15732 | 20 | 1.765243 | index 1.766750 at 680 nm, 1.763894 at 740 nm |
| 10 | -1340.7257 | 3 | air |  |
| 11 | 57.57686 | 18 | 1.584386 | index 1.585345 at 680 nm, 1.583521 at 740 nm |
| 12 | -137.15029 | 4 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 13 | 36.71642 | 13.5 | air |  |
| 14 | infinity | 13.5 | air | aperture stop |
| 15 | -36.71642 | 4 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 16 | 137.15029 | 18 | 1.584386 | index 1.585345 at 680 nm, 1.583521 at 740 nm |
| 17 | -57.57686 | 3 | air |  |
| 18 | 1340.7257 | 20 | 1.765243 | index 1.766750 at 680 nm, 1.763894 at 740 nm |
| 19 | -80.15732 | 0.5 | air |  |
| 20 | 78.87721 | 22 | 1.765243 | index 1.766750 at 680 nm, 1.763894 at 740 nm |
| 21 | 291.02215 | 26.4 | air |  |
| 22 | 81.13535 | 12 | 1.739564 | index 1.741513 at 680 nm, 1.737835 at 740 nm |
| 23 | 155.98445 | 19.9 | air |  |
| 24 | -90.83981 | 5 | 1.790843 | index 1.793622 at 680 nm, 1.788390 at 740 nm |
| 25 | 684.98492 | 2 | air |  |
| 26 | infinity | 12.7 | 1.512802 | index 1.513615 at 680 nm, 1.512066 at 740 nm |
| 27 | infinity | 0.99 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.03 | mm | 0.1 | printed | Table 2 |
| magnification | magnification |  | -1 |  | 0.003 | printed | Table 2 |
| bf | distance from the last surface to the image |  | 0.99 | mm | 0.02 | printed | Table 2 (D0) |
| total_length | distance from object to image |  | 319.98 | mm | 0.02 | printed | Table 2 (OWD) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat glasses at both ends are the cover glasses. No Abbe numbers are printed, only the index
  at three wavelengths.
- The text prints 9.50 for the space after surface 47 of the patent (19 here). The other half of
  the lens is the same mirrored and has 0.50 there.
- The text prints the index 1.7652243 for one lens; the same glass is 1.765243 in the other half.
- The table was read by an AI from the text of the patent and traced before it was taken.
