# Endoscope microscope objective, 7 elements

- lens: US12788225B2/embodiment-1
- source: US12788225B2
- example: Embodiment 1, in text.md
- type: endoscope microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope microscope objective by Anhui Dendrite Medical Equipment from the patent "Endoscopic
same axis-maintaining system, coaxial optical system, and endoscopic imaging system and application
thereof". It has 7 elements with spherical surfaces only. It works in salt water at a numerical
aperture of 0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.5.
- Field: object heights up to 0.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.33304 / 55.794 | salt water, starts at the object |
| 2 | infinity | 2.503 | 1.8919 / 37.134 | element 1 |
| 3 | -2.562 | 1.624 | air |  |
| 4 | 10.108 | 2.432 | 1.52841 / 76.453 | element 2 |
| 5 | -5.901 | 0.12 | air |  |
| 6 | 6.446 | 0.949 | 1.85478 / 24.799 | element 3 |
| 7 | 2.303 | 1.525 | 1.52841 / 76.453 | element 4 |
| 8 | -11.7 | 0.119 | air |  |
| 9 | 2.074 | 2.5 | 1.755 / 52.319 | element 5 |
| 10 | 1.712 | 1.025 | air |  |
| 11 | -0.842 | 1.911 | 1.85478 / 24.799 | element 6 |
| 12 | -2.331 | 0.12 | air |  |
| 13 | 3.449 | 1.663 | 1.963 / 24.114 | element 7 |
| 14 | 12.021 | 1.012 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 0 mm | 1.012 | mm | 0.04 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is the object: the thickness behind it is the working distance in salt water. So the
  object distance is 0.
- The numbers on the object side are printed: numerical aperture 0.5 and a field of 0.5 mm. The file
  reads the field as the full diameter.
- The table gives a magnification of -3.0 and light that is telecentric at the image, as the text
  says.
- The patent describes a small microscope objective at the tip of an endoscope, which shows cells in
  the body.
- The text prints the radius of surface 9 as 2.704. The file has 2.074 (two digits swapped): only
  then is the picture sharp at a numerical aperture of 0.5 (all axis rays within 0.002 mm), 1.02 mm
  behind the last surface where the patent puts it, and the ratio f2/f3 = 3.69 of Table 2 comes out.
  With 2.704 the picture would lie 7.1 mm behind the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
