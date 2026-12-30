# Lithography lens for 157 nm, NA 0.85, 4 aspheric surfaces

- lens: US7154677B2/table-6
- source: US7154677B2
- example: Table 6, FIG. 10, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 29 lenses, 22 of them of calcium fluoride to keep the colors together.
The aspheric surfaces sit where the beam is narrow or where the lenses are small, because small
aspheric surfaces are easier to make and to test.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.63 nm, the wavelength of the patent: SiO2 1.6590812 and CaF2 1.5587782.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22.7761 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 7.15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.95821 | 3.641 | CaF2 |  |
| 2 | 243.24465 | 5.2309 | air |  |
| 3 | 2472.77263 | 9.2265 | CaF2 |  |
| 4 | -132.46523 | 0.3958 | air |  |
| 5 | 544.60759 | 8.6087 | CaF2 |  |
| 6 | -188.98512 | 0.6007 | air |  |
| 7 | 180.26444 | 10.3984 | CaF2 |  |
| 8 | -394.70139 | 0.4244 | air |  |
| 9 | 101.06312 | 12.8236 | CaF2 |  |
| 10 | -691.58627 | 0.5111 | air | asphere |
| 11 | 135.75849 | 3.1245 | CaF2 |  |
| 12 | 57.03094 | 16.2396 | air |  |
| 13 | -268.26919 | 5.9149 | CaF2 |  |
| 14 | 116.53669 | 10.9654 | air |  |
| 15 | -142.54676 | 3.2195 | SiO2 |  |
| 16 | 100.09171 | 16.1921 | air |  |
| 17 | -83.03185 | 3.2311 | SiO2 |  |
| 18 | -453.73264 | 5.1711 | air | asphere |
| 19 | -167.92924 | 12.056 | CaF2 |  |
| 20 | -93.29791 | 0.4204 | air |  |
| 21 | -1270.46545 | 24.2891 | CaF2 |  |
| 22 | -90.8954 | 1.1471 | air |  |
| 23 | 266.81271 | 25.6379 | CaF2 |  |
| 24 | -171.23687 | 0.3519 | air |  |
| 25 | 82.41217 | 26.8409 | CaF2 |  |
| 26 | 529.17259 | 0.5132 | air | asphere |
| 27 | 81.87977 | 8.2278 | CaF2 |  |
| 28 | 64.06536 | 22.9801 | air |  |
| 29 | -259.83061 | 3.3437 | SiO2 |  |
| 30 | 124.29419 | 13.5357 | air |  |
| 31 | -197.29109 | 3 | SiO2 |  |
| 32 | 87.83707 | 24.5613 | air |  |
| 33 | -64.97274 | 4.617 | SiO2 |  |
| 34 | 1947.71288 | 9.3909 | air |  |
| 35 | -182.16003 | 7.8052 | CaF2 |  |
| 36 | -118.8295 | 0.3753 | air |  |
| 37 | -633.93522 | 19.7976 | CaF2 |  |
| 38 | -115.14087 | 0.3706 | air |  |
| 39 | 2647.04517 | 19.8039 | CaF2 |  |
| 40 | -197.41705 | 2.7167 | air |  |
| 41 | 668.45083 | 30.1057 | CaF2 |  |
| 42 | -322.45899 | 0.0001 | air |  |
| 43 | infinity | 0.3948 | air |  |
| 44 | infinity | 0 | air | diaphragm |
| 45 | 395.84774 | 16.8734 | CaF2 |  |
| 46 | -635.79877 | 0.35 | air |  |
| 47 | 165.2888 | 28.1341 | CaF2 |  |
| 48 | -698.21798 | 15.6657 | air |  |
| 49 | -175.54365 | 7.9803 | SiO2 |  |
| 50 | -571.27581 | 9.7972 | air |  |
| 51 | -265.73712 | 11.6714 | CaF2 |  |
| 52 | -156.05301 | 0.35 | air |  |
| 53 | 79.45912 | 22.6348 | CaF2 |  |
| 54 | 199.2646 | 0.35 | air |  |
| 55 | 67.01872 | 15.8836 | CaF2 |  |
| 56 | 140.01631 | 8.605 | air |  |
| 57 | 2265.71693 | 4.0939 | SiO2 | asphere |
| 58 | 167.0605 | 2.0915 | air |  |
| 59 | 102.24013 | 24.5664 | CaF2 |  |
| 60 | 662.00756 | 9.474 | air |  |
| 61 | infinity | 0.0001 | air |  |

SiO2 is fused silica with the index 1.6590812; CaF2 is calcium fluoride with the index 1.5587782.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 79.80946 | -2.135364E-07 | 5.6257E-11 | -3.9122939E-15 | -2.4089766E-19 | 3.0268982E-23 | 1.437923E-26 |
| 18 | -1.660595 | -1.2449719E-08 | -3.9565E-11 | -1.0241741E-15 | -1.9631485E-18 | 1.1604236E-21 | -4.669584E-25 |
| 26 | -0.1614147 | 1.4130608E-08 | -9.747553E-13 | 2.0478684E-16 | -1.7732262E-19 | 2.9715991E-23 | -1.9032581E-27 |
| 57 | 0 | -1.8139679E-08 | 2.6109069E-12 | 2.3340548E-15 | 2.9943791E-19 | -1.3596787E-21 | 2.1788235E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | 0.0001 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the blur grows from 28 um on the axis to 61 um at the edge of the field. No single
  misprint was found that explains it. The best one leaves 9.5 um.
- Three exponents of aspheric constants are corrected. For surface 10 the patent prints C2 =
  0.56257E+10, and E-10 is used. For surface 26 it prints C2 = -0.9747553E-11, and E-12 is used. For
  surface 57 it prints C4 = 0.29943791E-17, and E-18 is used. With the last two as printed, the path
  difference on the axis is 75 waves.
- The indices are not printed. Those of calcium fluoride and quartz glass at 157.63 nm are chosen
  here so that the reduction is four and the image falls on the wafer. The rest of the path
  difference can come from this.
- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 16.876 mm gives the printed length of 579.5 mm from mask to wafer.
- The gas between the lenses is helium, and nitrogen at both ends. Both are taken with index 1.
- Aperture: the numerical aperture 0.85 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed diagonal of the image field is 14.3 mm. This is half of it.
- Off the axis the light only meets within 18 micrometers at half the picture and 37 at its edge (rms
  radius). So more misprints are left, probably in the aspheric constants of surface 18 or 26. They were
  not found.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.4
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
