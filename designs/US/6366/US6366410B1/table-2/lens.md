# Lens that images the reticle masking blades, 4.73 times larger, 248 nm

- lens: US6366410B1/table-2
- source: US6366410B1
- example: Table 2, FIG. 5, in text.md
- type: lithography, lenses
- elements: 9
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -4.73
- wavelength_um: 0.24833
- reading: AI

## Description

A lens of the illumination of a wafer stepper, by Carl Zeiss (called REMA objective). It makes a
sharp image of the blades that frame the light onto the reticle. It has only eight lenses of quartz
glass, four of them with an aspheric surface. A flat mirror can be put into the long space behind
the diaphragm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.33 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.615 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.6.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.076 | 39.343 | SiO2 |  |
| 2 | -58.772 | 7.28 | air |  |
| 3 | 769.933 | 46.491 | SiO2 |  |
| 4 | -154.827 | 24.882 | air | asphere |
| 5 | 251.853 | 42.379 | SiO2 |  |
| 6 | -5038.206 | 177.092 | air |  |
| 7 | 1206.092 | 26.134 | SiO2 |  |
| 8 | -382.601 | 2.521 | air | asphere |
| 9 | infinity | 16 | air | diaphragm |
| 10 | infinity | 48.808 | air |  |
| 11 | 220.678 | 54.515 | SiO2 |  |
| 12 | -329.344 | 23.787 | air |  |
| 13 | -2544.603 | 12.265 | SiO2 | asphere |
| 14 | 107.244 | 178.887 | air |  |
| 15 | infinity | 312.788 | air |  |
| 16 | -634.092 | 24.232 | SiO2 |  |
| 17 | -177.052 | 24.158 | air |  |
| 18 | -1168.238 | 15.641 | SiO2 |  |
| 19 | -3520.69 | 9.182 | air | asphere |
| 20 | infinity | 4 | SiO2 |  |
| 21 | infinity | 60 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.1151204 | 3.6489383E-08 | 1.6169445E-12 | -7.0228033E-17 | 3.6695356E-21 | 0 |
| 8 | -0.01464591 | 3.706003E-08 | 9.257726E-13 | -1.0037407E-17 | 2.9843433E-21 | 0 |
| 13 | 3.903e-05 | -1.3705523E-09 | -9.0824867E-13 | 8.1297785E-17 | -5.6418498E-21 | 0 |
| 19 | -0.00015001 | 1.7085177E-08 | 1.837306E-11 | -4.9871601E-15 | 6.1193181E-19 | -2.3186913E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 4.73 |  | 0.0189 | printed | text |
| image | paraxial image behind the last surface of the table |  | 60 | mm | 1 | printed | last thickness of the table |
| length | distance from the object to the image |  | 1200 | mm | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.6 at the object is printed for the first example and used here
  too.
- The index of quartz glass is not printed. 1.50839 at 248.33 nm is used, and the magnification
  fits.
- The lens lights the reticle and does not have to be free of errors. The paraxial image is 0.6 to
  0.9 mm behind the printed plane and the best focus 0.1 mm in front of it.
- The patent numbers the object plane as the first surface, so its numbers are higher by one (and by
  500).
- Check of the table: with the full aperture the light on the axis has path differences of about 1.6
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
