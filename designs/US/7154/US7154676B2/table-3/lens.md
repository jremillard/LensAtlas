# Lithography lens without mirrors for 158 nm, NA 0.93

- lens: US7154676B2/table-3
- source: US7154676B2
- example: Table 3, FIG. 2, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.93
- wavelength_um: 0.157629
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a very high aperture
for a lens in air. It has 29 lenses and plates of calcium fluoride, and 12 surfaces are aspheric.
The beam is narrow at only one place, which keeps the lens short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.629 nm, the wavelength of the patent: CaF2 1.55929035. The gas between the lenses
  has an index of its own in the table: N2V157 1.00031429.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.01749824 from surface 1, in a medium N2V157.
- Stop: surface 44.
- Numerical aperture at the object 0.2325.
- Field: image heights up to 10.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.905032434 | N2V157 |  |
| 2 | 19166.1396149 | 5.960085409 | CaF2 | asphere |
| 3 | 119.172116093 | 3.094631417 | N2V157 |  |
| 4 | 160.220213679 | 6.25437456 | CaF2 | asphere |
| 5 | 162.519152248 | 27.782451972 | N2V157 |  |
| 6 | -94.077615349 | 6.711100917 | CaF2 |  |
| 7 | 434.801298224 | 4.386889894 | N2V157 | asphere |
| 8 | 645.264518232 | 33.749703361 | CaF2 |  |
| 9 | -148.333939508 | 0.52119788 | N2V157 |  |
| 10 | 709.275977518 | 29.000976049 | CaF2 | asphere |
| 11 | -317.503191065 | 0.562186502 | N2V157 |  |
| 12 | 259.994970434 | 20.919102516 | CaF2 |  |
| 13 | 776.574450968 | 0.791803254 | N2V157 |  |
| 14 | 215.152145251 | 73.117973823 | CaF2 |  |
| 15 | 20868.3478995 | 0.52119788 | N2V157 |  |
| 16 | 202.49348325 | 23.070977801 | CaF2 |  |
| 17 | 558.418132627 | 0.52119788 | N2V157 |  |
| 18 | 186.405556634 | 13.439476629 | CaF2 |  |
| 19 | 267.922416674 | 0.52119788 | N2V157 |  |
| 20 | 200.469246207 | 33.723938177 | CaF2 |  |
| 21 | 125.811608898 | 9.365001399 | N2V157 |  |
| 22 | 248.201572583 | 5.9565472 | CaF2 |  |
| 23 | 223.381908745 | 25.172315656 | N2V157 | asphere |
| 24 | -94.45355436 | 6.25437456 | CaF2 |  |
| 25 | 485.764221114 | 17.150487522 | N2V157 |  |
| 26 | -117.021217251 | 16.344741038 | CaF2 |  |
| 27 | 453.448396924 | 18.745918625 | N2V157 |  |
| 28 | -192.539933332 | 12.040746634 | CaF2 |  |
| 29 | -10110.9422967 | 7.631352005 | N2V157 |  |
| 30 | -598.47670433 | 24.995144443 | CaF2 |  |
| 31 | -277.690546428 | 2.270348155 | N2V157 | asphere |
| 32 | -357.341411711 | 31.502092471 | CaF2 |  |
| 33 | -124.901240251 | 18.757658255 | N2V157 |  |
| 34 | 262.323405524 | 9.339597466 | CaF2 |  |
| 35 | 178.66662418 | 28.718074096 | N2V157 |  |
| 36 | 686.201269935 | 9.311366752 | CaF2 | asphere |
| 37 | 309.588340572 | 9.899187354 | N2V157 |  |
| 38 | 334.27239714 | 35.656478162 | CaF2 |  |
| 39 | -969.269108454 | 0.543015101 | N2V157 |  |
| 40 | 408.715545997 | 57.937117409 | CaF2 |  |
| 41 | -306.960999184 | 22.291849608 | N2V157 | asphere |
| 42 | -196.79776134 | 11.7269523 | CaF2 |  |
| 43 | -394.026784416 | 27.5490308 | N2V157 | asphere |
| 44 | infinity | -7.445684 | N2V157 | diaphragm |
| 45 | 324.234131088 | 11.7269523 | CaF2 | asphere |
| 46 | 208.898767751 | 12.784071759 | N2V157 |  |
| 47 | 239.964906784 | 70.88353185 | CaF2 |  |
| 48 | -736.057578242 | 0.747525039 | N2V157 | asphere |
| 49 | 249.829910804 | 61.833878347 | CaF2 |  |
| 50 | -825.134407817 | 1.050234898 | N2V157 | asphere |
| 51 | 119.514360013 | 29.939342632 | CaF2 |  |
| 52 | 151.480856759 | 1.047402614 | N2V157 |  |
| 53 | 117.64739628 | 45.612524461 | CaF2 |  |
| 54 | 398.984860293 | 9.16354926 | N2V157 |  |
| 55 | 10414.7275069 | 11.628662517 | CaF2 |  |
| 56 | 294.280794199 | 2.821757461 | N2V157 |  |
| 57 | 237.014551128 | 16.4170434 | CaF2 |  |
| 58 | 5516.09853717 | 2.01033468 | N2V157 |  |
| 59 | infinity | 2.34539046 | CaF2 |  |
| 60 | infinity | 6.7011156 | N2V157 |  |

CaF2 is calcium fluoride with the index 1.55929035. N2V157 is nitrogen with the index 1.00031429.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.0420075E-08 | 3.81876586E-11 | 5.03315092E-15 | -3.49627521E-18 | 8.55465831E-22 | -1.10162987E-25 | 0 |
| 4 | 0 | 5.00885457E-07 | -6.73594057E-11 | -5.63021479E-15 | 5.2587466E-18 | -1.7271295E-21 | 3.18784558E-25 | -2.59898831E-29 |
| 7 | 0 | 1.63223882E-08 | -1.63813024E-12 | -1.0882838E-16 | -5.14236275E-20 | -4.70980651E-24 | 2.65671689E-27 | -2.41428161E-31 |
| 10 | 0 | 1.08458836E-08 | 6.34606387E-13 | -4.79999941E-17 | -3.88550006E-21 | -7.97813456E-26 | 5.17810873E-29 | -3.15751405E-33 |
| 23 | 0 | 1.86228378E-07 | 1.34530827E-11 | 1.90817638E-15 | 2.47700195E-20 | 1.48998352E-22 | -3.26357684E-26 | 6.39194153E-30 |
| 31 | 0 | 3.00166168E-08 | -2.58415596E-12 | -8.33331517E-17 | 1.36287634E-21 | 4.56615511E-25 | -3.21288704E-29 | 0 |
| 36 | 0 | 7.42096101E-09 | -2.14890363E-13 | 2.10259884E-18 | 2.93924925E-22 | -3.44512052E-26 | 3.42432345E-30 | -2.42014198E-35 |
| 41 | 0 | -8.35434016E-10 | -6.91469747E-14 | -2.02033656E-18 | 2.25402896E-24 | 3.72242911E-28 | 3.20803731E-31 | 0 |
| 43 | 0 | -1.52986987E-09 | -1.10887104E-14 | -1.19044876E-18 | -2.65113635E-23 | 1.01435593E-27 | 1.25351252E-31 | -9.10473118E-36 |
| 45 | 0 | -9.04760702E-09 | -1.63991553E-14 | 7.44005317E-18 | -2.09009335E-23 | 4.81547907E-27 | 1.0732947E-31 | -6.06561304E-36 |
| 48 | 0 | -1.01554668E-09 | 1.70305715E-13 | 2.95803828E-19 | 4.48800481E-23 | 3.60194072E-27 | 3.09218205E-32 | 1.11798441E-36 |
| 50 | 0 | 1.93111104E-09 | 8.65128317E-14 | 6.586699E-21 | -2.03332737E-23 | -2.20168557E-29 | -6.84618723E-32 | 4.14434278E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.93 |  | 0.0093 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6.7011156 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C6 (A14) of surface 4 is printed as 3.13784558e-25. 3.18784558e-25 is used.
  Light from the edge of the field shows it: as printed the blur in the image is 5 micrometers
  there, with this value 0.1 micrometer.
- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The whole length from reticle to wafer is 1000.00 mm, as printed.
- Aperture: the numerical aperture 0.93 at the image is printed. The one at the object is this times
  the magnification.
- Field: the field size of 12 x 17 mm is printed. This is half its diagonal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
