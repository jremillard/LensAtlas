# Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 4

- lens: US6084723A/embodiment-4
- source: US6084723A
- example: Table 7, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4
- numerical_aperture: 0.3
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for steppers with the i line of mercury (365 nm) and a large image field, by Nikon,
from the patent "Exposure apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 66.958 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.12.
- Field: image heights up to 25.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -590.3602 | 17.187 | 1.61536 |  |
| 2 | -247.2986 | 11.149 | air |  |
| 3 | -141.4186 | 12.5 | 1.61298 |  |
| 4 | 592.7528 | 8.779 | air |  |
| 5 | 1693.5 | 35.323 | 1.61536 |  |
| 6 | -181.2212 | 1.297 | air |  |
| 7 | 359.69 | 31.975 | 1.61536 |  |
| 8 | -436.8156 | 0.417 | air |  |
| 9 | 272.679 | 16.667 | 1.61536 |  |
| 10 | 203.2115 | 5.189 | air |  |
| 11 | 249.706 | 27.859 | 1.48734 |  |
| 12 | -833.3333 | 0.417 | air |  |
| 13 | 150.8961 | 26.445 | 1.61536 |  |
| 14 | 92.976 | 25.814 | air |  |
| 15 | -494.8144 | 12.5 | 1.61536 |  |
| 16 | 154.4961 | 52.083 | air |  |
| 17 | -109.5902 | 18.03 | 1.61298 |  |
| 18 | -4166.67 | 18.75 | air |  |
| 19 | -558.4031 | 33.333 | 1.48734 |  |
| 20 | -153.2906 | 16.83 | air |  |
| 21 | -510.6857 | 19.362 | 1.61536 |  |
| 22 | -249.6976 | 0.417 | air |  |
| 23 | 2759.07 | 33.333 | 1.48734 |  |
| 24 | -204.7557 | 0.417 | air |  |
| 25 | 198.3871 | 25.098 | 1.61536 |  |
| 26 | 765.2665 | 0.417 | air |  |
| 27 | 186.3753 | 19.881 | 1.61536 |  |
| 28 | 369.6797 | 1.171 | air |  |
| 29 | 172.2863 | 20.796 | 1.61536 |  |
| 30 | 239.5223 | 12.69 | air |  |
| 31 | 470.2886 | 23.902 | 1.61536 |  |
| 32 | 82.5312 | 16.699 | air |  |
| 33 | -210.5282 | 29.277 | 1.61298 |  |
| 34 | 173.4522 | 19.71 | air |  |
| 35 | infinity | 5.844 | air | stop |
| 36 | -161.8557 | 12.5 | 1.61298 |  |
| 37 | -966.7899 | 27.185 | air |  |
| 38 | -564.2941 | 16.575 | 1.61536 |  |
| 39 | -188.0721 | 0.417 | air |  |
| 40 | 542.4653 | 13.931 | 1.61536 |  |
| 41 | -18771.98 | 0.417 | air |  |
| 42 | 227.1766 | 29.254 | 1.48734 |  |
| 43 | -237.4964 | 0.417 | air |  |
| 44 | 217.3657 | 22.437 | 1.61536 |  |
| 45 | -992.8784 | 7.486 | air |  |
| 46 | -257.7989 | 12.5 | 1.61298 |  |
| 47 | 117.9183 | 1.851 | air |  |
| 48 | 120.6975 | 25.724 | 1.61535 |  |
| 49 | 1294.79 | 0.417 | air |  |
| 50 | 193.0318 | 32.321 | 1.48734 |  |
| 51 | -587.1447 | 28.79 | air |  |
| 52 | -811.6837 | 20.343 | 1.61536 |  |
| 53 | -240.9737 | 22.422 | air |  |
| 54 | -125.4616 | 12.5 | 1.61536 |  |
| 55 | 152.5752 | 0.417 | air |  |
| 56 | 76.9324 | 18.904 | 1.61536 |  |
| 57 | 2095.86 | 24.679 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.4 |  | 0.0016 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.3. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 51.9 mm.
- Stop: the text puts it in the air gap after surface 34, without a distance. The table here has it
  19.71 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.3 the path difference on the axis is 0.0058 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
