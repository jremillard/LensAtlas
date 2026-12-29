# Ultraviolet camera lens, 24.9 mm, 1:10

- lens: US7057804B2/embodiment-2
- source: US7057804B2
- example: Embodiment 2, table 2 in text.md
- type: inspection lens
- elements: 8
- surfaces: sphere
- materials: quartz and fluorite, three indices each
- configurations: 1
- object: finite
- focal_length_mm: 24.9
- f_number: 2.7
- magnification: -0.1
- wavelength_um: 0.33, 0.25, 0.365
- reading: AI

## Description

A camera lens for ultraviolet light of 250 to 365 nm, by Pentax. It makes a picture ten times
smaller than the object. It uses only quartz and fluorite, which let ultraviolet through, and is
corrected for color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The main wavelength is 330 nm.

## System

- Object at a distance of 267.611 from surface 1.
- Stop: 2.43 behind surface 8, as printed in the patent.
- Numerical aperture at the object 0.01852.
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.139 | 1.98 | quartz |  |
| 2 | 32.429 | 0.45 | air |  |
| 3 | 40.347 | 4.94 | fluorite |  |
| 4 | -22.903 | 0.2 | air |  |
| 5 | 27.029 | 7.92 | fluorite |  |
| 6 | -15.467 | 0.35 | air |  |
| 7 | -15.068 | 1.5 | quartz |  |
| 8 | -36.307 | 4.34 | air |  |
| 9 | 35.851 | 1 | quartz |  |
| 10 | 8.706 | 0.1 | air |  |
| 11 | 9.101 | 4.94 | fluorite |  |
| 12 | -37.51 | 0.2 | air |  |
| 13 | 16.408 | 9.14 | fluorite |  |
| 14 | -9.3 | 0.24 | air |  |
| 15 | -9.446 | 1 | quartz |  |
| 16 | 9.88 | 10 | air |  |
| 17 | infinity | 0.75 | quartz | cover plate |
| 18 | infinity | 4.07 | air |  |

Indices of the patent at 330, 250 and 365 nm: quartz 1.48059, 1.50745, 1.47454, fluorite 1.44909,
1.46730, 1.44491.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 330 nm | 24.9 | mm | 0.0996 | printed | head of table 2 |
| image | paraxial image behind the last surface | 330 nm | 4.07 | mm | 0.05 | printed | text in front of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- Aperture: the printed effective F-number at the image is 2.7. The numerical aperture at the object
  is calculated from it and the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
