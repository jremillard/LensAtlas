# Ultraviolet camera lens, 24.95 mm, 1:10

- lens: US7057804B2/embodiment-3
- source: US7057804B2
- example: Embodiment 3, table 3 in text.md
- type: inspection lens
- elements: 8
- surfaces: sphere
- materials: quartz and fluorite, three indices each
- configurations: 1
- object: finite
- focal_length_mm: 24.95
- f_number: 2.5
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

- Object at a distance of 264.878 from surface 1.
- Stop: 6.27 behind surface 8, as printed in the patent.
- Numerical aperture at the object 0.02.
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.941 | 2 | quartz |  |
| 2 | -50 | 0.2 | air |  |
| 3 | -54.156 | 4.2 | fluorite |  |
| 4 | -15.288 | 0.2 | air |  |
| 5 | 31.108 | 7.44 | fluorite |  |
| 6 | -14.609 | 0.36 | air |  |
| 7 | -13.763 | 1.2 | quartz |  |
| 8 | 1059.491 | 8.13 | air |  |
| 9 | 33.193 | 1 | quartz |  |
| 10 | 8.712 | 0.1 | air |  |
| 11 | 8.895 | 6.76 | fluorite |  |
| 12 | -25.012 | 0.2 | air |  |
| 13 | 11.133 | 5.75 | fluorite |  |
| 14 | -11.918 | 0.2 | air |  |
| 15 | -11.529 | 1.68 | quartz |  |
| 16 | 8.037 | 10 | air |  |
| 17 | infinity | 0.75 | quartz | cover plate |
| 18 | infinity | 3.95 | air |  |

Indices of the patent at 330, 250 and 365 nm: quartz 1.48059, 1.50745, 1.47454, fluorite 1.44909,
1.46730, 1.44491.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 330 nm | 24.95 | mm | 0.0998 | printed | head of table 3 |
| image | paraxial image behind the last surface | 330 nm | 3.95 | mm | 0.05 | printed | text in front of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- Aperture: the printed effective F-number at the image is 2.5. The numerical aperture at the object
  is calculated from it and the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
