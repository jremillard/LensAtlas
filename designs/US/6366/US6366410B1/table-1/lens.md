# Lens that images the reticle masking blades, 4.444 times larger, 248 nm

- lens: US6366410B1/table-1
- source: US6366410B1
- example: Table 1, FIG. 1, in text.md
- type: lithography, lenses
- elements: 7
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -4.444
- wavelength_um: 0.24833
- reading: AI

## Description

A lens of the illumination of a wafer stepper, by Carl Zeiss (called REMA objective). It makes a
sharp image of the blades that frame the light onto the reticle. It has only seven lenses of quartz
glass, three of them with an aspheric surface. A flat mirror can be put into the long space behind
the diaphragm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.33 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.24 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.6.
- Field: object heights up to 9.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.258 | 46.424 | SiO2 |  |
| 2 | -66.551 | 0.633 | air |  |
| 3 | 881.696 | 45.341 | SiO2 |  |
| 4 | -190.791 | 0.924 | air |  |
| 5 | 374.111 | 47.958 | SiO2 |  |
| 6 | -287.518 | 222.221 | air | asphere |
| 7 | infinity | 17.9 | air | diaphragm |
| 8 | infinity | 79.903 | air |  |
| 9 | 164.908 | 52.35 | SiO2 |  |
| 10 | -1246.141 | 27.586 | air | asphere |
| 11 | 280.226 | 19.58 | SiO2 |  |
| 12 | 114.495 | 133.941 | air |  |
| 13 | infinity | 365.253 | air |  |
| 14 | -216.48 | 12.551 | SiO2 |  |
| 15 | -113.446 | 1.399 | air |  |
| 16 | -329.056 | 10.797 | SiO2 | asphere |
| 17 | -552.687 | 60 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.00640071 | 3.47156E-08 | 8.02432E-14 | -7.69512E-18 | 1.57667E-22 | 0 |
| 10 | 0.00104108 | 4.31697E-08 | -5.64977E-14 | -1.25201E-17 | 4.86357E-22 | 0 |
| 16 | 0.00121471 | -9.91033E-08 | -1.3079E-12 | -4.14621E-15 | 2.00482E-18 | -3.92671E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 4.444 |  | 0.0178 | printed | text |
| image | paraxial image behind the last surface of the table |  | 60 | mm | 1 | printed | last thickness of the table |
| length | distance from the object to the image |  | 1200 | mm | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.6 at the object is printed.
- The index of quartz glass is not printed. 1.50839 at 248.33 nm is used, and the magnification
  fits.
- The lens lights the reticle and does not have to be free of errors. The paraxial image is 0.6 to
  0.9 mm behind the printed plane and the best focus 0.1 mm in front of it.
- The patent numbers the object plane as the first surface, so its numbers are higher by one.
- Field: the patent gives the diameter of the object field, 19 mm. That of the image is 84.2 mm.
- Check of the table: with the full aperture the light on the axis has path differences of about 2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
